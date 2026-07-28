from flask import Flask, render_template, request, redirect, url_for
from operations_csv import curd_csv as ops
from operations_csv.visualizations import (
    get_student_performance_chart,
    get_all_students_comparison,
    get_class_statistics,
    calculate_average
)

# Define the Flask app so decorators can use it
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('homepage.html')


@app.route('/about')
def about_page():
    return render_template('about.html')


@app.route('/overview', methods=['GET', 'POST'])
def overview():
    students = ops.read_all()
    
    # Generate visualizations for overview
    class_stats_chart = get_class_statistics(students) if students else None
    comparison_chart = get_all_students_comparison(students) if students else None
    
    if request.method == 'POST':
        student_id = request.form.get('student_id','').strip()
        if student_id:
            # redirect to student detail if found, otherwise back to overview
            student = ops.get(student_id)
            if student:
                return redirect(url_for('student_detail', student_id=student_id, source='overview'))
        return render_template('overview.html', error='Student not found', 
                             class_stats_chart=class_stats_chart,
                             comparison_chart=comparison_chart,
                             students=students)
    return render_template('overview.html', class_stats_chart=class_stats_chart,
                         comparison_chart=comparison_chart, students=students)

def calculate_average(student):
    """Calculate average score for a student"""
    subjects = ['1st_Language','2nd_Language','3rd_Language','Mathematics','Science','Social']
    values = []
    for sub in subjects:
        v = student.get(sub, '')
        try:
            values.append(float(v))
        except Exception:
            pass
    return round(sum(values)/len(values), 1) if values else 0

@app.route('/dashboard')
def Dashboard():
    students = ops.read_all()
    # Add average and performance data
    for student in students:
        student['average'] = calculate_average(student)
        if student['average'] >= 85:
            student['performance'] = 'Excellent'
            student['performance_color'] = 'success'
        elif student['average'] >= 70:
            student['performance'] = 'Good'
            student['performance_color'] = 'info'
        elif student['average'] >= 50:
            student['performance'] = 'Pass'
            student['performance_color'] = 'warning'
        else:
            student['performance'] = 'Needs Improvement'
            student['performance_color'] = 'danger'
    
    # Generate class statistics chart
    class_stats_chart = get_class_statistics(students) if students else None
    comparison_chart = get_all_students_comparison(students) if students else None
    
    return render_template('dashboard.html', students=students, 
                         class_stats_chart=class_stats_chart,
                         comparison_chart=comparison_chart)

@app.route('/students/add', methods=['GET','POST'])
def add_student():
    if request.method == 'POST':
        record = {
            'Student_ID': request.form['student_id'],
            'Name': request.form['name'],
            '1st_Language': request.form.get('1st_language',''),
            '2nd_Language': request.form.get('2nd_language',''),
            '3rd_Language': request.form.get('3rd_language',''),
            'Mathematics': request.form.get('mathematics',''),
            'Science': request.form.get('science',''),
            'Social': request.form.get('social',''),
        }
        ops.add(record)
        return redirect(url_for('Dashboard'))
    return render_template('add_student.html')

@app.route('/students/<student_id>/edit', methods=['GET','POST'])
def edit_student(student_id):
    student = ops.get(student_id)
    if request.method == 'POST':
        updates = {
            'Name': request.form.get('name',''),
            '1st_Language': request.form.get('1st_language',''),
            '2nd_Language': request.form.get('2nd_language',''),
            '3rd_Language': request.form.get('3rd_language',''),
            'Mathematics': request.form.get('mathematics',''),
            'Science': request.form.get('science',''),
            'Social': request.form.get('social',''),
        }
        ops.update(student_id, updates)
        return redirect(url_for('Dashboard'))
    return render_template('edit_student.html', student=student)

@app.route('/students/<student_id>/delete', methods=['POST'])
def delete_student(student_id):
    ops.delete(student_id)
    return redirect(url_for('Dashboard'))


@app.route('/students/<student_id>')
def student_detail(student_id):
    student = ops.get(student_id)
    if not student:
        return redirect(url_for('Dashboard'))

    # compute average across numeric subject columns
    subjects = ['1st_Language','2nd_Language','3rd_Language','Mathematics','Science','Social']
    values = []
    for sub in subjects:
        v = student.get(sub, '')
        try:
            values.append(float(v))
        except Exception:
            continue
    avg = round(sum(values)/len(values), 1) if values else None

    if avg is None:
        remark = 'No marks'
    elif avg >= 85:
        remark = 'Excellent'
    elif avg >= 70:
        remark = 'Good'
    elif avg >= 50:
        remark = 'Pass'
    else:
        remark = 'Needs Improvement'

    # Generate visualization chart
    performance_chart = get_student_performance_chart(student)
    
    # Determine where back button should go
    back_source = request.args.get('source', 'dashboard')

    return render_template('student_detail.html', student=student, avg=avg, remark=remark,
                         performance_chart=performance_chart, back_source=back_source)


if __name__ == '__main__':
    app.run(debug=True)