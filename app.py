import os
from flask import Flask, render_template, request, redirect, session, flash
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'maaganga_secure_key_2024')

# Upload Configurations
app.config['GALLERY_FOLDER'] = 'static/img/course'
app.config['MANDATE_FOLDER'] = 'static/adm_upload/mandate'
app.config['SYLLABUS_FOLDER'] = 'static/adm_upload/syllabus'
app.config['SLIDER_FOLDER'] = 'static/img/slider'
app.config['FRA_FOLDER'] = 'static/adm_upload/fra'
os.makedirs(app.config['GALLERY_FOLDER'], exist_ok=True)
os.makedirs(app.config['MANDATE_FOLDER'], exist_ok=True)
os.makedirs(app.config['SYLLABUS_FOLDER'], exist_ok=True)
os.makedirs(app.config['SLIDER_FOLDER'], exist_ok=True)
os.makedirs(app.config['FRA_FOLDER'], exist_ok=True)

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get('MYSQLHOST', 'localhost'),
        user=os.environ.get('MYSQLUSER', 'root'),
        password=os.environ.get('MYSQLPASSWORD', ''),
        database=os.environ.get('MYSQLDATABASE', 'maaganga_db'),
        port=int(os.environ.get('MYSQLPORT', 3306))
    )

# --- AUTHENTICATION ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tbladmin WHERE username = %s", (username,))
        admin_user = cursor.fetchone()
        cursor.close()
        conn.close()

        # Check if user exists AND if the typed password matches the hashed password in DB
        if admin_user and check_password_hash(admin_user['password'], password):
            session['logged_in'] = True
            session['admin_id'] = admin_user['id']
            return redirect('/admin')
        
        error = "Invalid credentials."
    return render_template('login.html', error=error)

@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('admin_id', None)
    return redirect('/login')

# --- PUBLIC WEBSITE ROUTE ---
@app.route('/')
def index():
    page = request.args.get('page', 'body')
    allowed_pages = ['body', 'about', 'course', 'gallery', 'mandate', 'hospital', 'contact']
    if page not in allowed_pages:
        page = 'body'
        
    courses_data, gallery_data, mandate_data, slider_data = [], [], {}, []
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Academic years are needed on every page for the MUHS Mandate nav dropdown
    cursor.execute("SELECT * FROM tblacademicyear ORDER BY year_string ASC")
    nav_years = cursor.fetchall()
    selected_year = request.args.get('year')

    # FRA fee-structure documents are needed on every page for the FRA nav dropdown
    cursor.execute("SELECT * FROM tblfra ORDER BY fra_id ASC")
    nav_fra = cursor.fetchall()
    
    if page == 'course':
        cursor.execute("SELECT * FROM tblcourse ORDER BY crs_id ASC")
        courses_data = cursor.fetchall()
    elif page == 'gallery':
        cursor.execute("SELECT * FROM tblgallery ORDER BY gal_id DESC")
        gallery_data = cursor.fetchall()
    elif page == 'body':
        cursor.execute("SELECT * FROM tblslider ORDER BY slider_id ASC")
        slider_data = cursor.fetchall()
    elif page == 'mandate':
        if selected_year:
            cursor.execute("SELECT * FROM tblmandate WHERE academic_year=%s ORDER BY man_id ASC", (selected_year,))
        else:
            cursor.execute("SELECT * FROM tblmandate ORDER BY academic_year DESC, man_id ASC")
        for row in cursor.fetchall():
            year = row['academic_year']
            if year not in mandate_data:
                mandate_data[year] = []
            mandate_data[year].append(row)
            
    cursor.close()
    conn.close()
    return render_template('index.html', page_template=f"{page}.html", courses=courses_data, gallery=gallery_data, mandates=mandate_data, nav_years=nav_years, selected_year=selected_year, sliders=slider_data, current_page=page, nav_fra=nav_fra)

# --- ADMIN DASHBOARD ---
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if not session.get('logged_in'):
        return redirect('/login')
    
    if not session.get('admin_id'):
        session.pop('logged_in', None)
        return redirect('/login')

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    current_tab = request.args.get('tab', 'courses')
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        # --- SECURE PASSWORD CHANGE LOGIC ---
        if action == 'change_password':
            current_password = request.form.get('current_password')
            new_password = request.form.get('new_password')
            confirm_password = request.form.get('confirm_password')
            admin_id = session.get('admin_id')

            cursor.execute("SELECT password FROM tbladmin WHERE id=%s", (admin_id,))
            admin_data = cursor.fetchone()

            # Verify old password hash
            if admin_data and check_password_hash(admin_data['password'], current_password):
                if new_password == confirm_password:
                    # Generate a new secure hash and save it to the DB
                    hashed_new_password = generate_password_hash(new_password)
                    cursor.execute("UPDATE tbladmin SET password=%s WHERE id=%s", (hashed_new_password, admin_id))
                    flash('Password successfully updated!', 'success')
                else:
                    flash('New passwords do not match!', 'danger')
            else:
                flash('Incorrect current password!', 'danger')
            
            conn.commit()
            return redirect(f'/admin?tab={current_tab}')

        # Course Logic
        elif action == 'add_course':
            syllabus_filename = None
            syllabus_file = request.files.get('syllabus_pdf')
            if syllabus_file and syllabus_file.filename != '':
                syllabus_filename = secure_filename(syllabus_file.filename)
                syllabus_file.save(os.path.join(app.config['SYLLABUS_FOLDER'], syllabus_filename))
            cursor.execute("""
                INSERT INTO tblcourse (crs_name, crs_type, crs_univerisity, duration, mode, eligibility, documents, syllabus_link) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (request.form['crs_name'], request.form['crs_type'], request.form['crs_univerisity'], 
                  request.form['duration'], request.form['mode'], request.form['eligibility'], 
                  request.form['documents'], syllabus_filename))
            current_tab = 'courses'
            
        elif action == 'update_course':
            crs_id = request.form['crs_id']
            syllabus_file = request.files.get('syllabus_pdf')
            if syllabus_file and syllabus_file.filename != '':
                cursor.execute("SELECT syllabus_link FROM tblcourse WHERE crs_id=%s", (crs_id,))
                old = cursor.fetchone()
                if old and old['syllabus_link']:
                    try: os.remove(os.path.join(app.config['SYLLABUS_FOLDER'], old['syllabus_link']))
                    except: pass
                syllabus_filename = secure_filename(syllabus_file.filename)
                syllabus_file.save(os.path.join(app.config['SYLLABUS_FOLDER'], syllabus_filename))
            else:
                cursor.execute("SELECT syllabus_link FROM tblcourse WHERE crs_id=%s", (crs_id,))
                old = cursor.fetchone()
                syllabus_filename = old['syllabus_link'] if old else None
            cursor.execute("""
                UPDATE tblcourse SET crs_name=%s, crs_type=%s, crs_univerisity=%s, duration=%s, mode=%s, eligibility=%s, documents=%s, syllabus_link=%s 
                WHERE crs_id=%s
            """, (request.form['crs_name'], request.form['crs_type'], request.form['crs_univerisity'], 
                  request.form['duration'], request.form['mode'], request.form['eligibility'], 
                  request.form['documents'], syllabus_filename, crs_id))
            current_tab = 'courses'
        
        # GALLERY OPERATIONS
        elif action == 'upload_gallery':
            uploaded_files = request.files.getlist('images[]')
            for file in uploaded_files:
                if file and file.filename != '':
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(app.config['GALLERY_FOLDER'], filename))
                    cursor.execute("INSERT INTO tblgallery (image_path) VALUES (%s)", (filename,))
            current_tab = 'gallery'

        # HOME SLIDER OPERATIONS
        elif action == 'upload_slider':
            uploaded_files = request.files.getlist('slider_images[]')
            for file in uploaded_files:
                if file and file.filename != '':
                    filename = secure_filename(file.filename)
                    file.save(os.path.join(app.config['SLIDER_FOLDER'], filename))
                    cursor.execute("INSERT INTO tblslider (image_path) VALUES (%s)", (filename,))
            current_tab = 'slider'
        
        # Academic Year Logic
        elif action == 'add_year':
            try:
                cursor.execute("INSERT INTO tblacademicyear (year_string) VALUES (%s)", (request.form['year_string'],))
            except mysql.connector.IntegrityError: pass
            current_tab = request.form.get('return_tab', 'mandates')
        
        elif action == 'update_year':
            try:
                cursor.execute("UPDATE tblacademicyear SET year_string=%s WHERE id=%s", (request.form['year_string'], request.form['year_id']))
            except mysql.connector.IntegrityError: pass
            current_tab = request.form.get('return_tab', 'mandates')

        # Mandate Logic
        elif action == 'upload_mandate':
            file = request.files['pdf']
            if file.filename != '':
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['MANDATE_FOLDER'], filename))
                cursor.execute("INSERT INTO tblmandate (title, pdf_path, academic_year) VALUES (%s, %s, %s)", 
                               (request.form['title'], filename, request.form['academic_year']))
            current_tab = 'mandates'

        elif action == 'update_mandate':
            man_id = request.form['man_id']
            file = request.files.get('pdf')
            if file and file.filename != '':
                cursor.execute("SELECT pdf_path FROM tblmandate WHERE man_id=%s", (man_id,))
                old = cursor.fetchone()
                if old and old['pdf_path']:
                    try: os.remove(os.path.join(app.config['MANDATE_FOLDER'], old['pdf_path']))
                    except: pass
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['MANDATE_FOLDER'], filename))
            else:
                cursor.execute("SELECT pdf_path FROM tblmandate WHERE man_id=%s", (man_id,))
                old = cursor.fetchone()
                filename = old['pdf_path'] if old else None
            
            cursor.execute("UPDATE tblmandate SET title=%s, academic_year=%s, pdf_path=%s WHERE man_id=%s", 
                           (request.form['title'], request.form['academic_year'], filename, man_id))
            current_tab = 'mandates'

        # FRA / FEE STRUCTURE LOGIC
        elif action == 'upload_fra':
            file = request.files['pdf']
            if file.filename != '':
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['FRA_FOLDER'], filename))
                cursor.execute("INSERT INTO tblfra (title, pdf_path) VALUES (%s, %s)", 
                               (request.form['title'], filename))
            current_tab = 'fra'

        elif action == 'update_fra':
            fra_id = request.form['fra_id']
            file = request.files.get('pdf')
            if file and file.filename != '':
                cursor.execute("SELECT pdf_path FROM tblfra WHERE fra_id=%s", (fra_id,))
                old = cursor.fetchone()
                if old and old['pdf_path']:
                    try: os.remove(os.path.join(app.config['FRA_FOLDER'], old['pdf_path']))
                    except: pass
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['FRA_FOLDER'], filename))
            else:
                cursor.execute("SELECT pdf_path FROM tblfra WHERE fra_id=%s", (fra_id,))
                old = cursor.fetchone()
                filename = old['pdf_path'] if old else None

            cursor.execute("UPDATE tblfra SET title=%s, pdf_path=%s WHERE fra_id=%s", 
                           (request.form['title'], filename, fra_id))
            current_tab = 'fra'

        conn.commit()
        return redirect(f'/admin?tab={current_tab}')

    # Handle Deletions
    if 'delete_course' in request.args:
        cursor.execute("SELECT syllabus_link FROM tblcourse WHERE crs_id = %s", (request.args.get('delete_course'),))
        pdf = cursor.fetchone()
        if pdf and pdf['syllabus_link']:
            try: os.remove(os.path.join(app.config['SYLLABUS_FOLDER'], pdf['syllabus_link']))
            except: pass
        cursor.execute("DELETE FROM tblcourse WHERE crs_id = %s", (request.args.get('delete_course'),))
        conn.commit()
        return redirect('/admin?tab=courses')
    elif 'delete_gallery' in request.args:
        cursor.execute("SELECT image_path FROM tblgallery WHERE gal_id = %s", (request.args.get('delete_gallery'),))
        img = cursor.fetchone()
        if img:
            try: os.remove(os.path.join(app.config['GALLERY_FOLDER'], img['image_path']))
            except: pass
        cursor.execute("DELETE FROM tblgallery WHERE gal_id = %s", (request.args.get('delete_gallery'),))
        conn.commit()
        return redirect('/admin?tab=gallery')
    elif 'delete_slider' in request.args:
        cursor.execute("SELECT image_path FROM tblslider WHERE slider_id = %s", (request.args.get('delete_slider'),))
        img = cursor.fetchone()
        if img:
            try: os.remove(os.path.join(app.config['SLIDER_FOLDER'], img['image_path']))
            except: pass
        cursor.execute("DELETE FROM tblslider WHERE slider_id = %s", (request.args.get('delete_slider'),))
        conn.commit()
        return redirect('/admin?tab=slider')
    elif 'delete_year' in request.args:
        cursor.execute("DELETE FROM tblacademicyear WHERE id = %s", (request.args.get('delete_year'),))
        conn.commit()
        return redirect(f"/admin?tab={request.args.get('return_tab', 'mandates')}")
    elif 'delete_mandate' in request.args:
        cursor.execute("SELECT pdf_path FROM tblmandate WHERE man_id = %s", (request.args.get('delete_mandate'),))
        pdf = cursor.fetchone()
        if pdf:
            try: os.remove(os.path.join(app.config['MANDATE_FOLDER'], pdf['pdf_path']))
            except: pass
        cursor.execute("DELETE FROM tblmandate WHERE man_id = %s", (request.args.get('delete_mandate'),))
        conn.commit()
        return redirect('/admin?tab=mandates')
    elif 'delete_fra' in request.args:
        cursor.execute("SELECT pdf_path FROM tblfra WHERE fra_id = %s", (request.args.get('delete_fra'),))
        pdf = cursor.fetchone()
        if pdf:
            try: os.remove(os.path.join(app.config['FRA_FOLDER'], pdf['pdf_path']))
            except: pass
        cursor.execute("DELETE FROM tblfra WHERE fra_id = %s", (request.args.get('delete_fra'),))
        conn.commit()
        return redirect('/admin?tab=fra')

    # Fetch data
    cursor.execute("SELECT * FROM tblcourse ORDER BY crs_id DESC")
    courses = cursor.fetchall()
    cursor.execute("SELECT * FROM tblgallery ORDER BY gal_id DESC")
    gallery = cursor.fetchall()
    cursor.execute("SELECT * FROM tblslider ORDER BY slider_id ASC")
    sliders = cursor.fetchall()
    cursor.execute("SELECT * FROM tblmandate ORDER BY academic_year DESC, man_id DESC")
    mandates = cursor.fetchall()
    cursor.execute("SELECT * FROM tblfra ORDER BY fra_id DESC")
    fra_docs = cursor.fetchall()
    cursor.execute("SELECT * FROM tblacademicyear ORDER BY year_string DESC")
    academic_years = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('admin.html', courses=courses, gallery=gallery, sliders=sliders, mandates=mandates, fra_docs=fra_docs, academic_years=academic_years, active_tab=current_tab)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)