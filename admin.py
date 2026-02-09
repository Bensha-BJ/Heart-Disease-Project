from flask import *
from database import *
admin=Blueprint('admin',__name__)

@admin.route('/logout')
def logout():
    session.clear()  # Clear the session
    return redirect(url_for('public.home')) 


@admin.route('/adminhome')
def adminhome():
    if 'lid' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the shop."))

    myid = session['lid']
    return render_template("adminhome.html")

# @admin.route('/adminhome')
# def adminhome():
# 	return render_template("adminhome.html")

@admin.route('/apr_rej_dr')
def apr_rej_dr():
    data = {}

    # Check if the designer is logged in
    if 'lid' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the shop."))
    
    else:
        # Query to get doctors data
        q = "SELECT * FROM doctors INNER JOIN login USING(login_id)"
        res = select(q)
        data['doctor'] = res

        # Check if action is passed in the URL parameters
        if 'action' in request.args:
            action = request.args['action']
            id = request.args['id']
            log_id = request.args['log_id']
        else:
            action = None

        # If action is 'app', accept the doctor
        if action == 'app':
            q = "UPDATE doctors SET status='accepted' WHERE doctor_id='%s'" % (id)
            update(q)
            q = "UPDATE login SET user_type='doctor' WHERE login_id=(SELECT login_id FROM doctors WHERE doctor_id='%s')" % (id)
            update(q)
            return redirect(url_for('admin.apr_rej_dr'))

        # If action is 'block', remove the doctor
        if action == 'block':
            q = "UPDATE doctors SET status='removed' WHERE doctor_id='%s'" % (id)
            update(q)
            q = "UPDATE login SET user_type='pending' WHERE login_id='%s'" % (log_id)
            update(q)
            return redirect(url_for('admin.apr_rej_dr'))
    
    # Render the template with doctor data
    return render_template("apr_rej_dr.html", data=data)


@admin.route('/ad_user_details')
def user_details():
    data = {}
    
    # Check if the user is logged in by verifying if 'lid' is in session
    if 'lid' not in session:
        # If not logged in, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the shop."))

    else:
        # Query to fetch user details from the database
        query = "SELECT * FROM users"
        res = select(query)

        # Store the results in the data dictionary to pass to the template
        data['user'] = res
        
        # Return the rendered template with the fetched data
        return render_template("ad_user_details.html", data=data)


@admin.route('/ad_complaints')
def ad_complaints():
    data = {}
    
    # Check if the user is logged in by verifying if 'lid' is in session
    if 'lid' not in session:
        # If not logged in, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the shop."))

    else:
        # Query to fetch complaints along with user details
        c = "SELECT * FROM complaints INNER JOIN users USING(user_id)"
        res = select(c)
        
        # Store the results in the data dictionary to pass to the template
        data['complaint'] = res

    # Render the template with the fetched data
    return render_template("ad_complaints.html", data=data)

@admin.route('/top_rated_dr')
def top_rated_dr():
    data = {}
    
    # Check if the user is logged in by verifying if 'lid' is in session
    if 'lid' not in session:
        # If not logged in, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the shop."))

    else:
        # Query to fetch ratings and doctor details
        a = "SELECT * FROM ratings INNER JOIN doctors USING(doctor_id)"
        res = select(a)
        
        # Calculate average rating for each doctor
        for row in res:
            # Calculate average rating (assuming rating is a numeric field)
            rating_query = f"SELECT AVG(rate) AS avg_rating FROM ratings WHERE doctor_id = {row['doctor_id']}"
            avg_res = select(rating_query)
            row['avg_rating'] = avg_res[0]['avg_rating'] if avg_res else 0  # Add average rating to the row
        
        # Store the results in the data dictionary
        data['rating'] = res
    
    # Render the template with the fetched data
    return render_template("top_rated_dr.html", data=data)



@admin.route('/adminreply',methods=['get','post'])
def adminreply():

	if 'submit' in request.form:
		rply=request.form['reply']
		cid=request.args['cid']
		r="update complaints set reply = '%s' where complaint_id = '%s' "%(rply,cid)
        
		update(r)
		print(r,"ooooo")

		return redirect(url_for('admin.adminhome'))
	return render_template("adminreply.html")





@admin.route('/admin_view_pharmacy')
def admin_view_pharmacy():
    data = {}

    # Check if the designer is logged in
    if 'lid' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the shop."))
    
    else:
        # Query to get doctors data
        q = "SELECT * FROM pharmacy INNER JOIN login USING(login_id)"
        res = select(q)
        data['doctor'] = res

        # Check if action is passed in the URL parameters
        if 'action' in request.args:
            action = request.args['action']
            id = request.args['id']
            log_id = request.args['log_id']
        else:
            action = None

        # If action is 'app', accept the doctor
        if action == 'app':
            q = "UPDATE login SET user_type='pharmacy' WHERE login_id='%s'" % (log_id)
            update(q)
            return redirect(url_for('admin.admin_view_pharmacy'))

        # If action is 'block', remove the doctor
        if action == 'block':
            q = "UPDATE login SET user_type='pending' WHERE login_id='%s'" % (log_id)
            update(q)
            return redirect(url_for('admin.admin_view_pharmacy'))
    
    # Render the template with doctor data
    return render_template("admin_view_pharmacy.html", data=data)




@admin.route('/admin_add_category',methods=['get','post'])
def admin_add_category():
    data={}
    if 'submit' in request.form:
        category=request.form['category']
        i="insert into category values(null,'%s')"%(category)
        insert(i)
        flash("Your Category Add has been successfull ! ")
        return redirect(url_for('admin.adminhome'))
    se="select * from category"
    data['category']=select(se)
    if 'action' in request.args:
        action=request.args['action']
        id=request.args['id']
    else:
        action=None
    if action=="delete":
        se="delete from category where category_id='%s'"%(id)
        delete(se)
        flash("Your Category Deleted  successfull ! ")
        return redirect(url_for('admin.adminhome'))
    
    return render_template('admin_add_category.html',data=data)