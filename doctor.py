from flask import *
from database import *
from newcnn import *
import uuid
from keras import backend as K

doctor=Blueprint('doctor',__name__)
@doctor.route('/logout')
def logout():
    session.clear()  # Clear the session
    return redirect(url_for('public.home')) 
@doctor.route('/dr_home')
def dr_home():
    if 'doctor_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the Doctor."))

    myid = session['doctor_id']
    return render_template("dr_home.html")


@doctor.route('/dr_managefee', methods=['get', 'post'])
def dr_managefee():
    data = {}
    
    if 'doctor_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the Doctor."))
    else:
        if 'submit' in request.form:
            # date=request.form['date_time']
            fee = request.form['amount']
            f = "insert into fee values(null,'%s','%s',NOW())" % (session['doctor_id'], fee)
            insert(f)

        if "action" in request.args:
            action = request.args['action']
            fid = request.args['fid']
        else:
            action = None

        if action == "update":
            r = "select * from fee where fee_id='%s'" % (fid)
            res = select(r)
            data['fee'] = res

        if 'update' in request.form:
            fees = request.form['amount']
            # date_time=request.form['date_time']
            q = "update fee set amount='%s',date_time=NOW() where fee_id='%s'" % (fees, fid)
            update(q)
            return redirect(url_for('doctor.dr_managefee'))

        q = "select * from fee where doctor_id='%s'" % (session['doctor_id'])
        data['viewfees'] = select(q)
    
    return render_template("dr_managefee.html", data=data)


@doctor.route('/dr_consulting', methods=['get', 'post'])
def dr_consulting():
    data = {}
    
    if 'doctor_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the Doctor."))
    else:
        if 'submit' in request.form:
            days = request.form['date']
            # fee = request.form['fee']
            st_tym = request.form['start_time']
            ed_tym = request.form['end_time']

            b = "insert into consulting_times values(null,'%s','%s','%s','%s',curdate(),'pending')" % (session['doctor_id'], days, st_tym, ed_tym)
            cid=insert(b)
            # f = "insert into fee values(null,'%s','%s',curdate())" % (session['doctor_id'],fee)
            # insert(f)


        if "action" in request.args:
            action = request.args['action']
            cid = request.args['cid']
        else:
            action = None

        if action == "update":
            r = "select * from consulting_times where consulting_id='%s'" % (cid)
            data['consult'] = select(r)

        if 'update' in request.form:
            days = request.form['date']
            st_tym = request.form['start_time']
            ed_tym = request.form['end_time']
            c = "update consulting_times set day='%s', start_time='%s', end_time='%s' where consulting_id='%s'" % (days, st_tym, ed_tym, cid)
            update(c)
            return redirect(url_for('doctor.dr_consulting'))

        q = "select * from consulting_times where doctor_id='%s'" % (session['doctor_id'])
        data['times'] = select(q)
    
    return render_template("dr_consulting.html", data=data)


@doctor.route('/dr_fees', methods=['get', 'post'])
def dr_fees():
    data = {}
    
    if 'doctor_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the Doctor."))
    else:
        if 'submit' in request.form:
            fee = request.form['fee']

            b = "insert into fee values(null,'%s','%s',curdate())" % (session['doctor_id'],fee)
            cid=insert(b)
            # f = "insert into fee values(null,'%s','%s',curdate())" % (session['doctor_id'],fee)
            # insert(f)


        if "action" in request.args:
            action = request.args['action']
            cid = request.args['cid']
        else:
            action = None

        # if action == "update":
        q="select * from fee where doctor_id='%s'"%(session['doctor_id'])
        res=select(q)
        if res:
            data['feess'] = res

        if 'update' in request.form:
            fee = request.form['fee']
            c = "update fee set amount='%s', date_time=curdate() where doctor_id='%s'" % (fee, session['doctor_id'])
            update(c)
            return redirect(url_for('doctor.dr_fees'))

        q = "select * from consulting_times where doctor_id='%s'" % (session['doctor_id'])
        data['times'] = select(q)
    
    return render_template("dr_fees.html", data=data)



@doctor.route('/dr_booking')
def dr_booking():
	data={}

	#p="select * from bookings inner join payments using(booking_id)"
	# p="select * from users join bookings on users.user_id=bookings.user_id join payments on bookings.booking_id=payments.booking_id"
	p="SELECT * FROM users JOIN bookings ON users.user_id=bookings.user_id JOIN payments ON bookings.booking_id=payments.booking_id JOIN `consulting_times` ON `consulting_times`.`consulting_id`=`bookings`.`consulting_id` WHERE `doctor_id`='%s'"%(session['doctor_id'])
	res=select(p)
	data['paid']=res

	# q="select * from users inner join bookings using(user_id) where doctor_id='%s'"%(session['doctor_id'])
	q="SELECT * FROM users INNER JOIN bookings USING(user_id) INNER JOIN `consulting_times` USING(`consulting_id`) WHERE `doctor_id`='%s'"%(session['doctor_id'])
	res=select(q)
	data['patients']=res

	if 'action' in request.args:
		action = request.args['action']
		id = request.args['id']
	else:
		action=None

	if action == 'app':
		q = "update bookings set status='accepted' where booking_id='%s'"%(id)
		update(q)
		return redirect(url_for('doctor.dr_booking'))
        

	return render_template("dr_booking.html",data=data)

@doctor.route('/dr_chat')
def dr_chat():

	data={}
	c="select * from users inner join bookings using(user_id) inner join consulting_times using(consulting_id) where doctor_id='%s' group by user_id"%(session['doctor_id'])
	res=select(c)
	data['chat']=res

	#return redirect(url_for('doctor.dr_home'))

	return render_template("dr_chat.html",data=data)

@doctor.route('/dr_rply',methods=['get','post'])
def dr_rply():
    data={}
    lid=session['lid']
    data['lid']=lid
    did=request.args['did']
    if 'btn' in request.form:
        name=request.form['txt']
    
        q="insert into chat values(null,'%s','doctor','%s','user','%s',now())"%(lid,did,name)
        insert(q)
        return redirect(url_for('doctor.dr_rply',did=did))
    q="SELECT * FROM chat WHERE (sender_id='%s' AND receiver_id='%s') OR (sender_id='%s' AND receiver_id=('%s')) order by chat_id"%(lid,did,did,lid)
    print(q,"ooo")
    res=select(q)
    data['ress']=res
    return render_template('dr_rply.html',data=data,did=did)

@doctor.route('/dr_rating')
def dr_rating():
	data={}
	a="select * from ratings where doctor_id='%s'"%(session['doctor_id'])
	res=select(a)
	data['rating']=res

	return render_template("dr_rating.html",data=data)



import uuid
import os
from werkzeug.utils import secure_filename


# @doctor.route('/user_upload_images', methods=['GET', 'POST'])
# def user_upload_images():
#     data = {}
#     K.clear_session()
    
#     if 'submit' in request.form:
#         # Get the uploaded image
#         image = request.files['file']
#         user_id=request.args['user_id']
        
#         # Secure and save the image with a unique name
#         image_filename = secure_filename(image.filename)
#         path = "static/uploads/" + str(uuid.uuid4()) + "_" + image_filename
#         image.save(path)
        
#         # Get the prediction and the plot image path
#         out, plot_image_path = predict_cnn_lstm(path)
#         print("Prediction Output: ", out)
        
#         # Set the result text based on prediction
#         val = ""
#         out_result = ""
#         if out == 0:
#             val = "Fibrillation"
#             out_result = "The presence of atrial fibrillation, which is a rapid and irregular beating of the heart's upper chambers."
#         elif out == 1:
#             val = "Myocardial Infarction"
#             out_result = "ECG patterns associated with acute myocardial infarction or heart attack."
#         elif out == 2:
#             val = "Normal"
#             out_result = "Normal ECG pattern, indicating a healthy heart without any significant abnormalities."
#         elif out == 3:
#             val = "Block"
#             out_result = "The presence of conduction blockages or abnormalities, such as a bundle branch block or AV block."
#         elif out == 4:
#             val = "Supraventricular"
#             out_result = "Various supraventricular arrhythmias, abnormal heart rhythms originating from the upper chambers (atria)."
#         elif out == 5:
#             val = "Ventricular"
#             out_result = "The presence of ventricular arrhythmias, abnormal heart rhythms originating from the lower chambers (ventricles)."
        
#         myout_result=out_result.replace("'", "\\'")
        
#         # Insert the result and plot image into the database
#         q = "INSERT INTO `prediction` (prediction_id,user_id, ecg_img, val, ecg_result, plot_image_path, date) VALUES (null,'%s', '%s', '%s', '%s', '%s', CURDATE())" % (
#             user_id, path, val, myout_result, plot_image_path)
#         print("Database query:", q)
        
#         # Assuming `insert(q)` function exists to handle DB insertion
#         insert(q)
        
#         # Redirect to a page displaying the result
#         return redirect(url_for('doctor.doctor_view_ecg_result',user_id=user_id))
    
#     return render_template('user_upload_images.html', data=data)




@doctor.route('/doctor_view_ecg_result')
def doctor_view_ecg_result():
    data = {}
    user_id=request.args['user_id']
    q = "select * from prediction where user_id='%s' "%(user_id)
    res = select(q)
    data['view'] = res
    
    return render_template('doctor_view_ecg_result.html', data=data)


