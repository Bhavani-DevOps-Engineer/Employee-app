from flask import Blueprint, current_app, jsonify, request
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from .models import Employee, db

bp = Blueprint("api", __name__)

REQUIRED_FIELDS = ("name", "email", "department", "role")


def validate(data, partial=False):
    """Return an error message, or None if the data is valid."""
    if not isinstance(data, dict):
        return "Request body must be a JSON object"
    if not partial:
        missing = [f for f in REQUIRED_FIELDS if not data.get(f)]
        if missing:
            return f"Missing fields: {', '.join(missing)}"
    if "email" in data and "@" not in str(data["email"]):
        return "Invalid email"
    return None


# ---------- Health ----------

@bp.get("/health")
def health():
    """Liveness: the process is running."""
    return jsonify(status="ok", version=current_app.config["APP_VERSION"])


@bp.get("/ready")
def ready():
    """Readiness: the database is reachable."""
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify(status="ready")
    except Exception as exc:  # noqa: BLE001
        current_app.logger.error("Readiness check failed: %s", exc)
        return jsonify(status="not ready", error="database unavailable"), 503


# ---------- Employees CRUD ----------

@bp.get("/employees")
def list_employees():
    employees = Employee.query.order_by(Employee.id).all()
    return jsonify([e.to_dict() for e in employees])


@bp.get("/employees/<int:emp_id>")
def get_employee(emp_id):
    employee = db.session.get(Employee, emp_id)
    if employee is None:
        return jsonify(error="Employee not found"), 404
    return jsonify(employee.to_dict())


@bp.post("/employees")
def create_employee():
    data = request.get_json(silent=True)
    error = validate(data)
    if error:
        return jsonify(error=error), 400

    employee = Employee(**{f: data[f] for f in REQUIRED_FIELDS})
    db.session.add(employee)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify(error="Email already exists"), 409

    current_app.logger.info("Created employee id=%s", employee.id)
    return jsonify(employee.to_dict()), 201


@bp.put("/employees/<int:emp_id>")
def update_employee(emp_id):
    employee = db.session.get(Employee, emp_id)
    if employee is None:
        return jsonify(error="Employee not found"), 404

    data = request.get_json(silent=True)
    error = validate(data, partial=True)
    if error:
        return jsonify(error=error), 400

    for field in REQUIRED_FIELDS:
        if field in data:
            setattr(employee, field, data[field])
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify(error="Email already exists"), 409

    current_app.logger.info("Updated employee id=%s", emp_id)
    return jsonify(employee.to_dict())


@bp.delete("/employees/<int:emp_id>")
def delete_employee(emp_id):
    employee = db.session.get(Employee, emp_id)
    if employee is None:
        return jsonify(error="Employee not found"), 404

    db.session.delete(employee)
    db.session.commit()
    current_app.logger.info("Deleted employee id=%s", emp_id)
    return "", 204
