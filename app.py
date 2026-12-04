
from flask import Flask, render_template, request, redirect, url_for
from database import db
from sqlalchemy import text

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@127.0.0.1:3306/companyhub_db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def home():
    return "Welcome to CompanyHub!"


@app.route("/db-test")
def database_test():
    result = db.session.execute(
        text("SELECT COUNT(*) FROM employees")
    ).scalar()

    return f"Database connected! Number of employees: {result}"



@app.route("/employees")
def employees():

    search = request.args.get("search", "").strip()

    result = db.session.execute(
        text("""
            SELECT
                e.id,
                e.first_name,
                e.last_name,
                e.email,
                e.job_title,
                d.department_name
            FROM employees AS e
            INNER JOIN departments AS d
            ON e.department_id = d.id

            WHERE LOWER(e.first_name) LIKE LOWER(:search)
            OR LOWER(e.last_name) LIKE LOWER(:search)
            OR LOWER(CONCAT_WS(' ', e.first_name, e.last_name)) LIKE LOWER(:search)
            OR LOWER(e.email) LIKE LOWER(:search)
            OR LOWER(e.job_title) LIKE LOWER(:search)
            OR LOWER(d.department_name) LIKE LOWER(:search)

            ORDER BY e.first_name
        """),
        {"search": f"%{search}%"}
    )

    employees_list = result.fetchall()

    return render_template(
        "employees.html",
        employees=employees_list,
        search=search
    )



@app.route("/add-employee", methods=["GET", "POST"])
def add_employee():

    departments_result = db.session.execute(
        text("""
            SELECT id, department_name
            FROM departments
            ORDER BY department_name
        """)
    )
    departments_list = departments_result.fetchall()
    form_data = request.form if request.method == "POST" else {}

    if request.method == "POST":

        first_name = request.form["first_name"].strip()
        last_name = request.form["last_name"].strip()
        email = request.form["email"].strip()
        job_title = request.form["job_title"]
        department_id = request.form["department_id"]

        existing_name = db.session.execute(
            text("""
                SELECT id
                FROM employees
                WHERE LOWER(first_name) = LOWER(:first_name)
                AND LOWER(last_name) = LOWER(:last_name)
            """),
            {"first_name": first_name, "last_name": last_name}
        ).fetchone()

        if existing_name is not None:
            return render_template(
                "add_employee.html",
                departments=departments_list,
                form_data=form_data,
                error="An employee with this first and last name already exists."
            )

        existing_email = db.session.execute(
            text("""
                SELECT id
                FROM employees
                WHERE email = :email
            """),
            {"email": email}
        ).fetchone()

        if existing_email is not None:
            return render_template(
                "add_employee.html",
                departments=departments_list,
                form_data=form_data,
                error="This email address is already registered."
            )

        db.session.execute(
            text("""
                INSERT INTO employees
                (first_name, last_name, email, job_title, department_id)
                VALUES
                (:first_name, :last_name, :email, :job_title, :department_id)
            """),
            {
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "job_title": job_title,
                "department_id": department_id
            }
        )

        db.session.commit()

        return redirect(url_for("employees"))

    return render_template(
        "add_employee.html",
        departments=departments_list,
        form_data=form_data,
        error=None
    )



@app.route("/edit-employee/<int:employee_id>", methods=["GET", "POST"])
def edit_employee(employee_id):

    if request.method == "POST":

        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]
        job_title = request.form["job_title"]
        department_id = request.form["department_id"]

        existing_email = db.session.execute(
            text("""
                SELECT id
                FROM employees
                WHERE email = :email
                AND id != :employee_id
            """),
            {"email": email, "employee_id": employee_id}
        ).fetchone()

        if existing_email is not None:
            return "This email address is already registered!"

        db.session.execute(
            text("""
                UPDATE employees
                SET first_name = :first_name,
                    last_name = :last_name,
                    email = :email,
                    job_title = :job_title,
                    department_id = :department_id
                WHERE id = :employee_id
            """),
            {
                "first_name": first_name,
                "last_name": last_name,
                "email": email,
                "job_title": job_title,
                "department_id": department_id,
                "employee_id": employee_id
            }
        )

        db.session.commit()

        return redirect(url_for("employees"))

    employee_result = db.session.execute(
        text("""
            SELECT *
            FROM employees
            WHERE id = :employee_id
        """),
        {"employee_id": employee_id}
    )

    employee = employee_result.fetchone()

    if employee is None:
        return redirect(url_for("employees"))

    departments_result = db.session.execute(
        text("""
            SELECT id, department_name
            FROM departments
            ORDER BY department_name
        """)
    )

    departments_list = departments_result.fetchall()

    return render_template(
        "edit_employee.html",
        employee=employee,
        departments=departments_list
    )


@app.route(
    "/delete-employee/<int:employee_id>",
    methods=["POST"],
    endpoint="delete_employee"
)
def delete_employee(employee_id):

    employee = db.session.execute(
        text("""
            SELECT id
            FROM employees
            WHERE id = :employee_id
        """),
        {"employee_id": employee_id}
    ).fetchone()

    if employee is None:
        return redirect(url_for("employees"))

    assignment = db.session.execute(
        text("""
            SELECT id
            FROM assignments
            WHERE employee_id = :employee_id
        """),
        {"employee_id": employee_id}
    ).fetchone()

    if assignment is not None:
        return "Cannot delete an employee with assignment history!"

    db.session.execute(
        text("""
            DELETE FROM employees
            WHERE id = :employee_id
        """),
        {"employee_id": employee_id}
    )

    db.session.commit()

    return redirect(url_for("employees"))




@app.route("/dashboard")
def dashboard():

    total_employees = db.session.execute(
        text("SELECT COUNT(*) FROM employees")
    ).scalar()

    total_computers = db.session.execute(
        text("SELECT COUNT(*) FROM computers")
    ).scalar()

    available_computers = db.session.execute(
        text("SELECT COUNT(*) FROM computers WHERE status = 'Available'")
    ).scalar()

    assigned_computers = db.session.execute(
        text("SELECT COUNT(*) FROM computers WHERE status = 'Assigned'")
    ).scalar()

    departments_result = db.session.execute(
        text("""
            SELECT
                d.department_name,
                COUNT(e.id) AS employee_count
            FROM departments AS d
            LEFT JOIN employees AS e
                ON d.id = e.department_id
            GROUP BY d.id, d.department_name
            ORDER BY employee_count DESC
        """)
    )

    department_stats = [
        {
            "name": row.department_name,
            "count": row.employee_count
        }
        for row in departments_result.fetchall()
    ]

    return render_template(
        "dashboard.html",
        total_employees=total_employees,
        total_computers=total_computers,
        available_computers=available_computers,
        assigned_computers=assigned_computers,
        department_stats=department_stats
    )

@app.route("/computers")
def computers():

    search = request.args.get("search", "").strip()

    result = db.session.execute(
        text("""
            SELECT
                id,
                brand,
                model,
                serial_number,
                purchase_date,
                status
            FROM computers
            WHERE LOWER(brand) LIKE LOWER(:search)
            OR LOWER(model) LIKE LOWER(:search)
            OR LOWER(serial_number) LIKE LOWER(:search)
            OR LOWER(status) LIKE LOWER(:search)
            OR CAST(purchase_date AS CHAR) LIKE :search
            ORDER BY brand, model
        """),
        {"search": f"%{search}%"}
    )

    computers_list = result.fetchall()

    return render_template(
        "computers.html",
        computers=computers_list,
        search=search
    )

@app.route("/add-computer", methods=["GET", "POST"])
def add_computer():

    form_data = request.form if request.method == "POST" else {}

    if request.method == "POST":

        brand = request.form["brand"].strip()
        model = request.form["model"].strip()
        serial_number = request.form["serial_number"].strip()
        purchase_date = request.form["purchase_date"]

        existing_serial = db.session.execute(
            text("""
                SELECT id
                FROM computers
                WHERE serial_number = :serial_number
            """),
            {"serial_number": serial_number}
        ).fetchone()

        if existing_serial is not None:
            return render_template(
                "add_computer.html",
                form_data=form_data,
                error="A computer with this serial number already exists."
            )

        db.session.execute(
            text("""
                INSERT INTO computers
                (brand, model, serial_number, purchase_date, status)
                VALUES
                (:brand, :model, :serial_number, :purchase_date, 'Available')
            """),
            {
                "brand": brand,
                "model": model,
                "serial_number": serial_number,
                "purchase_date": purchase_date
            }
        )

        db.session.commit()

        return redirect(url_for("computers"))

    return render_template(
        "add_computer.html",
        form_data=form_data,
        error=None
    )


@app.route("/edit-computer/<int:computer_id>", methods=["GET", "POST"])
def edit_computer(computer_id):

    if request.method == "POST":

        brand = request.form["brand"]
        model = request.form["model"]
        serial_number = request.form["serial_number"]
        purchase_date = request.form["purchase_date"]

        existing_serial = db.session.execute(
            text("""
                SELECT id
                FROM computers
                WHERE serial_number = :serial_number
                AND id != :computer_id
            """),
            {"serial_number": serial_number, "computer_id": computer_id}
        ).fetchone()

        if existing_serial is not None:
            return "This serial number is already registered!"

        db.session.execute(
            text("""
                UPDATE computers
                SET brand = :brand,
                    model = :model,
                    serial_number = :serial_number,
                    purchase_date = :purchase_date
                WHERE id = :computer_id
            """),
            {
                "brand": brand,
                "model": model,
                "serial_number": serial_number,
                "purchase_date": purchase_date,
                "computer_id": computer_id
            }
        )

        db.session.commit()

        return redirect(url_for("computers"))

    result = db.session.execute(
        text("""
            SELECT *
            FROM computers
            WHERE id = :computer_id
        """),
        {"computer_id": computer_id}
    )

    computer = result.fetchone()

    if computer is None:
        return redirect(url_for("computers"))

    return render_template(
        "edit_computer.html",
        computer=computer
    )


@app.route("/delete-computer/<int:computer_id>", methods=["POST"])
def delete_computer(computer_id):

    computer = db.session.execute(
        text("""
            SELECT status
            FROM computers
            WHERE id = :computer_id
        """),
        {"computer_id": computer_id}
    ).fetchone()

    if computer is None:
        return redirect(url_for("computers"))

    if computer.status == "Assigned":
        return "Cannot delete a computer that is currently assigned!"

    assignment = db.session.execute(
        text("""
            SELECT id
            FROM assignments
            WHERE computer_id = :computer_id
        """),
        {"computer_id": computer_id}
    ).fetchone()

    if assignment is not None:
        return "Cannot delete a computer with assignment history!"

    db.session.execute(
        text("""
            DELETE FROM computers
            WHERE id = :computer_id
        """),
        {"computer_id": computer_id}
    )

    db.session.commit()

    return redirect(url_for("computers"))




@app.route("/assignments")
def assignments():

    status = request.args.get("status", "all")
    if status not in {"all", "active", "returned"}:
        status = "all"

    query = """
        SELECT
            a.id,
            c.id AS computer_id,
            e.first_name,
            e.last_name,
            c.brand,
            c.model,
            c.serial_number,
            a.assigned_date,
            a.returned_date
        FROM assignments AS a

        INNER JOIN employees AS e
        ON a.employee_id = e.id

        INNER JOIN computers AS c
        ON a.computer_id = c.id
    """

    if status == "active":
        query += " WHERE a.returned_date IS NULL"

    elif status == "returned":
        query += " WHERE a.returned_date IS NOT NULL"

    query += " ORDER BY a.id DESC"

    result = db.session.execute(text(query))

    assignments_list = result.fetchall()

    return render_template(
        "assignments.html",
        assignments=assignments_list,
        status=status
    )



@app.route("/add-assignment", methods=["GET", "POST"])
def add_assigment():

    if request.method == "POST":

        employee_id = request.form["employee_id"]
        computer_id = request.form["computer_id"]
        assigned_date = request.form["assigned_date"]

        computer = db.session.execute(
            text("""
                SELECT status
                FROM computers
                WHERE id = :computer_id
            """),
            {"computer_id": computer_id}
        ).fetchone()

        if computer is None or computer.status != "Available":
            return "This computer is not available!"

        employee = db.session.execute(
            text("""
                SELECT id
                FROM employees
                WHERE id = :employee_id
            """),
            {"employee_id": employee_id}
        ).fetchone()

        if employee is None:
            return "Selected employee does not exist!"

        db.session.execute(
            text("""
                INSERT INTO assignments
                (employee_id, computer_id, assigned_date)
                VALUES
                (:employee_id, :computer_id, :assigned_date)
            """),
            {
                "employee_id": employee_id,
                "computer_id": computer_id,
                "assigned_date": assigned_date
            }
        )

        db.session.execute(
            text("""
                UPDATE computers
                SET status = 'Assigned'
                WHERE id = :computer_id
            """),
            {"computer_id": computer_id}
        )

        db.session.commit()

        return redirect(url_for("assignments"))

    employees_result = db.session.execute(
        text("""
            SELECT id, first_name, last_name
            FROM employees
            ORDER BY first_name
        """)
    )

    employees_list = employees_result.fetchall()

    computers_result = db.session.execute(
        text("""
            SELECT id, brand, model, serial_number
            FROM computers
            WHERE status = 'Available'
            ORDER BY brand
        """)
    )

    computers_list = computers_result.fetchall()

    return render_template(
        "add_assigment.html",
        employees=employees_list,
        computers=computers_list
    )



@app.route("/return-computer/<int:assignment_id>", methods=["POST"])
def return_computer(assignment_id):

    assignment = db.session.execute(
        text("""
            SELECT computer_id
            FROM assignments
            WHERE id = :assignment_id
            AND returned_date IS NULL
        """),
        {"assignment_id": assignment_id}
    ).fetchone()

    if assignment is None:
        return redirect(url_for("assignments"))

    db.session.execute(
        text("""
            UPDATE assignments
            SET returned_date = CURRENT_DATE
            WHERE id = :assignment_id
        """),
        {"assignment_id": assignment_id}
    )

    db.session.execute(
        text("""
            UPDATE computers
            SET status = 'Available'
            WHERE id = :computer_id
        """),
        {"computer_id": assignment.computer_id}
    )

    db.session.commit()

    return redirect(url_for("assignments"))





if __name__ == "__main__":
    print(app.url_map)
    app.run(debug=True)
