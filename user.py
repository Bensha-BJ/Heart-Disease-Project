from flask import *
from database import *
# from ml import *
from newcnn import *
import uuid
from keras import backend as K

user=Blueprint('user',__name__)
@user.route('/logout')
def logout():
    session.clear()  # Clear the session
    return redirect(url_for('public.home')) 


@user.route('/us_home')
def us_home():
    if 'user_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the User."))

    myid = session['user_id']
    return render_template("us_home.html")



# import uuid
# import os
# from werkzeug.utils import secure_filename


# @user.route('/user_upload_images', methods=['GET', 'POST'])
# def user_upload_images():
#     data = {}
#     K.clear_session()
    
#     if 'submit' in request.form:
#         # Get the uploaded image
#         image = request.files['file']
        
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
#             session['user_id'], path, val, myout_result, plot_image_path)
#         print("Database query:", q)
        
#         # Assuming `insert(q)` function exists to handle DB insertion
#         insert(q)
        
#         # Redirect to a page displaying the result
#         return redirect(url_for('user.user_view_ecg_result'))
    
#     return render_template('user_upload_images.html', data=data)



# @user.route('/user_upload_images',methods=['get','post'])
# def user_upload_images():
# 	data={}
# 	K.clear_session()
# 	if 'submit' in request.form:
# 		image=request.files['file']
# 		path="static/uploads/"+str(uuid.uuid4())+image.filename
# 		image.save(path)
# 		out=predict_cnn_lstm(path)
# 		print("outtttttttttttttttttttttttttttttt",out)
# 		val=""
# 		out_result=""
# 		if out == 0:
# 			val="Fibrillation"
# 			out_result="The presence of atrial fibrillation, which is a rapid and irregular beating of the hearts upper chambers . Atrial fibrillation can lead to an increased risk of stroke and other complications."

# 		elif out== 1:
# 			val="Myocardial Infarction"
# 			out_result="ECG patterns associated with acute myocardial infarction or heart attack. It indicates the presence of abnormalities in the ECG resulting from a blockage in the coronary arteries, which leads to inadequate blood supply to the heart muscle."
# 		elif out == 2:
# 			val="Normal"
# 			out_result="Normal ECG pattern, indicating a healthy heart without any significant abnormalities. It serves as a reference for comparison with abnormal ECG patterns."
# 		elif out == 3:
# 			val="Block"
# 			out_result="The presence of conduction blockages or abnormalities, such as a bundle branch block or AV block. These conditions disrupt the normal electrical conduction in the heart."
# 		elif out == 4:
# 			val="Supraventricular"
# 			out_result="This can refer to various supraventricular arrhythmias, which are abnormal heart rhythms originating from the upper chambers (atria) of the heart. Examples include atrial tachycardia or atrial flutter."
# 		elif out == 5:
# 			val="Ventricular"
# 			out_result="The presence of ventricular arrhythmias, which are abnormal heart rhythms originating from the lower chambers (ventricles) of the heart. Examples include ventricular tachycardia or ventricular fibrillation."
# 		# else:
# 		# 	val="No_disease"
# 		q="INSERT INTO `prediction` VALUES(NULL,'%s','%s','%s','%s',CURDATE())"%(session['user_id'],path,val,out_result)
# 		print("myqqqqqqqq",q)
# 		insert(q)
# 		return redirect(url_for('user.user_view_ecg_result'))
		
# 	return render_template('user_upload_images.html',data=data)
# @user.route('/user_upload_images', methods=['GET', 'POST'])
# def user_upload_images():
    # data = {}
    # K.clear_session()
    
    # if 'submit' in request.form:
    #     image = request.files['file']
    #     path = "static/uploads/" + str(uuid.uuid4()) + image.filename
    #     image.save(path)
        
    #     # Predict using CNN and LSTM
    #     cnn_pred, lstm_pred = predict_cnn_lstm(path)
    #     print("Predictions:", cnn_pred)

    #     # Select the final prediction (you can modify this logic if needed)
    #     final_pred = max(cnn_pred)  # Taking the highest prediction as the result

    #     # Define disease names and explanations
    #     disease_dict = {
    #         0: ("Fibrillation", "The presence of atrial fibrillation, which is a rapid and irregular beating of the hearts upper chambers. Atrial fibrillation can lead to an increased risk of stroke and other complications."),
    #         1: ("Myocardial Infarction", "ECG patterns associated with acute myocardial infarction or heart attack. It indicates abnormalities in the ECG resulting from a blockage in the coronary arteries, which leads to inadequate blood supply to the heart muscle."),
    #         2: ("Normal", "Normal ECG pattern, indicating a healthy heart without any significant abnormalities. It serves as a reference for comparison with abnormal ECG patterns."),
    #         3: ("Block", "The presence of conduction blockages or abnormalities, such as a bundle branch block or AV block. These conditions disrupt the normal electrical conduction in the heart."),
    #         4: ("Supraventricular", "This can refer to various supraventricular arrhythmias, which are abnormal heart rhythms originating from the upper chambers (atria) of the heart. Examples include atrial tachycardia or atrial flutter."),
    #         5: ("Ventricular", "The presence of ventricular arrhythmias, which are abnormal heart rhythms originating from the lower chambers (ventricles) of the heart. Examples include ventricular tachycardia or ventricular fibrillation."),
    #     }

    #     # Get disease name and result
    #     val, out_result = disease_dict.get(final_pred, ("Unknown", "No disease detected."))

    #     # Insert prediction result into the database
    #     query = "INSERT INTO `prediction` VALUES(NULL, '%s', '%s', '%s', '%s', CURDATE())" % (session['user_id'], path, val, out_result)
    #     print("SQL Query:", query)
    #     insert(query)  # Ensure `insert(query)` is correctly implemented in your database helper
        
    #     return redirect(url_for('user.user_view_ecg_result'))

    # return render_template('user_upload_images.html', data=data)

###############################################################################################################################




import uuid
import os
from werkzeug.utils import secure_filename


@user.route('/user_upload_images.html', methods=['GET', 'POST'])
def user_upload_images():
    data = {}
    
    q = "select * from prediction where user_id='%s' ORDER BY prediction_id DESC " % (session['user_id'])
    res = select(q)
    data['view'] = res
    
    if 'submit' in request.form:
        # Get the uploaded image
        image = request.files['file']
        user_id=session['user_id']
        
        # Secure and save the image with a unique name
        image_filename = secure_filename(image.filename)
        path = "static/uploads/" + str(uuid.uuid4()) + "_" + image_filename
        image.save(path)
        
        # Get the prediction and the plot image path
        out, plot_image_path = predict_cnn_lstm(path)
        print("Prediction Output: ", out)
        
        # Set the result text based on prediction
        val = ""
        out_result = ""
        if out == 0:
            val = "Fibrillation"
            out_result = "The presence of atrial fibrillation, which is a rapid and irregular beating of the heart's upper chambers."
        elif out == 1:
            val = "Myocardial Infarction"
            out_result = "ECG patterns associated with acute myocardial infarction or heart attack."
        elif out == 2:
            val = "Normal"
            out_result = "Normal ECG pattern, indicating a healthy heart without any significant abnormalities."
        elif out == 3:
            val = "Block"
            out_result = "The presence of conduction blockages or abnormalities, such as a bundle branch block or AV block."
        elif out == 4:
            val = "Supraventricular"
            out_result = "Various supraventricular arrhythmias, abnormal heart rhythms originating from the upper chambers (atria)."
        elif out == 5:
            val = "Ventricular"
            out_result = "The presence of ventricular arrhythmias, abnormal heart rhythms originating from the lower chambers (ventricles)."
        
        myout_result=out_result.replace("'", "\\'")
        
        # Insert the result and plot image into the database
        q = "INSERT INTO `prediction` (prediction_id,user_id, ecg_img, val, ecg_result, plot_image_path, date) VALUES (null,'%s', '%s', '%s', '%s', '%s', CURDATE())" % (
            user_id, path, val, myout_result, plot_image_path)
        print("Database query:", q)
        
        # Assuming `insert(q)` function exists to handle DB insertion
        insert(q)
        
        # Redirect to a page displaying the result

        return redirect(url_for('user.user_view_ecg_result',user_id=user_id))
    
    return render_template('user_upload_images.html', data=data)




################################################################################################################################


@user.route('/user_view_ecg_result')
def user_view_ecg_result():
    data = {}
    if 'user_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the User."))
    
    else:
        q = "select * from prediction where user_id='%s' ORDER BY prediction_id DESC LIMIT 1" % (session['user_id'])
        res = select(q)
        data['view'] = res
    
    return render_template('user_view_ecg_result.html', data=data)




@user.route('/us_viewdr')
def us_viewdr():
    data = {}
    if 'user_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the User."))
    
    else:
        # v = """
        # SELECT *, CONCAT(`doctors`.`doctor_id`) AS doct_id
        # FROM doctors
        # INNER JOIN consulting_times ON doctors.doctor_id = consulting_times.doctor_id
        # INNER JOIN fee ON doctors.doctor_id = fee.doctor_id 
        # LEFT JOIN ratings ON ratings.doctor_id = doctors.doctor_id
        # GROUP BY consulting_id order by rate desc
        # """
        v = """
        SELECT *, CONCAT(`doctors`.`doctor_id`) AS doct_id
        FROM doctors
        INNER JOIN consulting_times ON doctors.doctor_id = consulting_times.doctor_id
        INNER JOIN fee ON doctors.doctor_id = fee.doctor_id 
        LEFT JOIN ratings ON ratings.doctor_id = doctors.doctor_id
        GROUP BY `doctors`.`doctor_id` order by rate desc
        """
        print("oiii njn ivide nokku", v)
        res = select(v)
        print(res, "haiiiiiiiiiiiiiiiiiiiiiiiiiiii")
        data['doctor'] = res
    
    return render_template("us_viewdr.html", data=data)




from datetime import datetime

@user.route('/us_bookdr', methods=['GET', 'POST'])
def us_bookdr():
    data = {}
    cid = request.args['cid']
    name = request.args['name']
    amount = request.args.get('amount')
    session['namess']=name
    data['namess']=name
    session['amountss']=amount
    data['amountss']=amount
    
    # Get current date and time for comparison
    current_datetime = datetime.now()
    current_date = current_datetime.strftime('%Y-%m-%d')
    current_time = current_datetime.strftime('%H:%M:%S')
    
    # Fetch all consulting times for this doctor
    q = "select * from consulting_times where doctor_id='%s'" % (cid)
    res = select(q)
    
    # Filter out past dates and times
    for r in res:
        if r['day'] < current_date:
            r['is_past'] = True
        elif r['day'] == current_date and r['start_time'] < current_time:
            r['is_past'] = True
        else:
            r['is_past'] = False
    
    data['booking'] = res
    data['current_date'] = current_date
    data['current_time'] = current_time
    
    if 'action' in request.args:
        action = request.args['action']
        con_id = request.args['con_id']
        
        if action == 'book':
            # Get the specific consulting time entry
            check_query = "SELECT * FROM consulting_times WHERE consulting_id='%s'" % (con_id)
            consult_data = select(check_query)
            
            if consult_data and len(consult_data) > 0:
                consult = consult_data[0]
                # Double check if it's not in the past before booking
                if (consult['day'] > current_date) or (consult['day'] == current_date and consult['start_time'] > current_time):
                    if consult['con_status'] != 'booked':
                        # Instead of direct booking, redirect to payment page
                        return redirect(url_for('user.payment_page', con_id=con_id, amount=amount))
                    else:
                        flash("This time slot is already booked.")
                else:
                    flash("Cannot book appointments in the past. Please select a future time slot.")
            else:
                flash("Invalid consulting time selected.")
            
    return render_template("us_bookdr.html", data=data, amount=amount)

@user.route('/payment_page', methods=['GET', 'POST'])
def payment_page():
    if request.method == 'POST':
        # Process the payment submission
        con_id = request.form.get('con_id')
        amount = request.form.get('amount')
        
        # Here you would typically integrate with a payment gateway
        # For now, we'll assume payment is successful
        
        # Complete the booking process
        c = "INSERT INTO bookings VALUES(null, '%s', '%s', '%s', curdate(), 'pending')" % (session['user_id'], con_id, amount)
        insert(c)
        er = "UPDATE `consulting_times` SET `con_status`='booked' WHERE `consulting_id`='%s'" % (con_id)
        update(er)
        
        flash("Payment successful! Your booking has been confirmed.")
        return redirect(url_for('user.user_view_booking'))
    
    # For GET requests, show the payment form
    con_id = request.args.get('con_id')
    amount = request.args.get('amount')
    
    # Get doctor details for the payment page
    doctor_query = """
    SELECT d.first_name, d.last_name, c.day, c.start_time, c.end_time 
    FROM consulting_times c 
    JOIN doctors d ON c.doctor_id = d.doctor_id 
    WHERE c.consulting_id = '%s'
    """ % (con_id)
    
    doctor_info = select(doctor_query)
    
    if not doctor_info:
        flash("Invalid consultation selection.")
        return redirect(url_for('user.us_bookdr'))
    
    return render_template("payment_page.html", doctor_info=doctor_info[0], con_id=con_id, amount=amount)
@user.route('/user_view_booking')
def user_view_booking():

	data={}
	c="SELECT * FROM doctors INNER JOIN consulting_times USING(doctor_id) INNER JOIN bookings USING(consulting_id) WHERE user_id='%s'"%(session['user_id'])
	res=select(c)
	data['view']=res

	#return redirect(url_for('user.us_home'))
	
	return render_template("user_view_booking.html",data=data)



@user.route('/us_chat')
def us_chat():

	data={}
	c="SELECT * FROM doctors INNER JOIN consulting_times USING(doctor_id) INNER JOIN bookings USING(consulting_id) WHERE user_id='%s' GROUP BY `consulting_times`.`doctor_id` "%(session['user_id'])
	res=select(c)
	data['chat']=res

	#return redirect(url_for('user.us_home'))
	
	return render_template("us_chat.html",data=data)

@user.route('/us_rply',methods=['get','post'])
def us_rply():
    data={}
    lid=session['lid']
    data['lid']=lid
    uid=request.args['uid']
    if 'btn' in request.form:
        name=request.form['txt']
    
        q="insert into chat values(null,'%s','user','%s','doctor','%s',now())"%(lid,uid,name)
        insert(q)
        return redirect(url_for('user.us_rply',uid=uid))
        #return redirect(url_for("us_rply",did=did))
    q="SELECT * FROM chat WHERE (sender_id='%s' AND receiver_id='%s') OR (sender_id='%s' AND receiver_id=('%s')) order by chat_id"%(lid,uid,uid,lid)
    # q="select * from chats where senderid='%s' and receiverid=( select login_id from doctors where doctor_id='%s' )"%(uid,did)
    print(q)
    res=select(q)
    data['ress']=res
    return render_template('us_rply.html',data=data,uid=uid)

@user.route('/us_complaints', methods=['get', 'post'])
def us_complaints():
    data = {}
    if 'user_id' not in session:
        # If not, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the User."))
    
    else:
        if 'submit' in request.form:
            complaint = request.form['complaint']

            c = "insert into complaints values(null, '%s', '%s', 'pending', curdate())" % (session['user_id'], complaint)
            insert(c)
            flash("Your Complaint has been successfull Send! We Will Get Back Soon")
            return redirect(url_for('user.us_home'))
        
        qc = "select * from complaints where user_id='%s'" % (session['user_id'])
        data['view'] = select(qc)

    return render_template("us_complaints.html", data=data)


@user.route('/us_reviewrate',methods=['get','post'])
def us_reviewrate():

	if 'submit' in request.form:
		rate=request.form['rate']
		review=request.form['review']
		did=request.args['doctor_id']


		r="insert into ratings values(null,'%s','%s','%s','%s',curdate())"%(session['user_id'],did,rate,review)
		insert(r)
		flash("Your Rating Add has been successfull ! ")
        

		return redirect(url_for('user.us_home'))

	return render_template("us_reviewrate.html")

@user.route('/makepayment',methods=['get','post'])
def makepayment():

	if 'submit' in request.form:
		dttym=request.form['date_time']
		bid=request.args['bid']

		p="insert into payments values(null,'%s','%s','pending')"%(bid,dttym)
		insert(p)
		flash("Your Payment has been successfull !")
        
        

		return redirect(url_for('user_my_booking'))

	return render_template("makepayment.html")








@user.route('/user_view_product',methods=['get','post'])
def user_view_product():
    data={}
    i="select * from products inner join category using(category_id)"
    data['view']=select(i)
    return render_template('cust_view_product.html',data=data)
@user.route('/user_view_seller',methods=['get','post'])
def user_view_seller():
    data={}
    id=request.args['id']
    i="select * from pharmacy where seller_id='%s'"%(id)
    data['seller']=select(i)
    return render_template('user_view_seller.html',data=data)



@user.route('/user_buy', methods=['GET', 'POST'])
def user_buy():
    data = {}
    amo1unt = request.args.get('amount')
    act = request.args.get('act')
    session['act'] = act
    if act == 'buys':
        data['outtt']= "Buy Product"
    else:
        data['outtt']= "Add to Cart"
    
    pid = request.args.get('id')
   
    data['amount'] = amo1unt
    # data['qty'] = qty
    data['pid'] = pid

    if 'submit' in request.form: 
        qty = request.form.get('requested_qty')
        amount = request.form.get('total_amount')
        
        # Check if the user already has a pending order
        query = "SELECT * FROM order_master WHERE user_id='%s' AND status='pending'" % (session['uid'])
        res = select(query)

        if res:
            # If an order exists, use its ID
            ordermasterid = res[0]['omid']
            update_query = "UPDATE order_master SET total=total+'%s' WHERE omid='%s'" % (amount, ordermasterid)
            update(update_query)
        else:
            # Create a new order if no pending order exists
            insert_query = "INSERT INTO order_master VALUES (NULL, '%s','%s', '%s', CURDATE(), 'pending')" % (session['uid'],0, amount)
            ordermasterid = insert(insert_query)  # Get the new order ID
        
        # Check if the product is already in order details
        check_query = "SELECT * FROM order_details WHERE omid='%s' AND products_id='%s'" % (ordermasterid, pid)
        res1 = select(check_query)

        if res1:
            # If the product exists in the order, update its quantity and amount
            update_query = "UPDATE order_details SET qty=qty+'%s', amount=amount+'%s' WHERE od_id='%s'" % (qty, amount, res1[0]['od_id'])
            update(update_query)
        else:
            # Otherwise, insert a new entry in order details
            insert_query = "INSERT INTO order_details VALUES (NULL, '%s', '%s', '%s', '%s')" % (ordermasterid, pid, qty, amount)
            insert(insert_query)
        if act == 'addtocarts':
            flash("Your Product Added to Cart Successfully !")
            return redirect(url_for('user.us_home'))
        elif act == 'buys':  
            return redirect(url_for('user.user_adddeliverydetails', omid=ordermasterid, amount=amount))
    
    return render_template('cust_buy.html', data=data)


@user.route('/user_makepayment',methods=['get','post'])
def user_makepayment():
    data={}
    amount = request.args.get('amount')
    
    
    # pid = request.args.get('id')

    data['amount'] = amount
    if 'payment' in request.form:
        id=request.args['omid']
        did=request.args['id']

        q="select * from order_details where omid='%s'"%(id)
        res=select(q)
        flag=0
        for rs in res:
            q="select * from products where products_id='%s' and qty<'%s'"%(rs['products_id'],rs['qty'])
            ress=select(q)
            if ress:
                flag=1
                break
        if flag==1:
            flash("Insufficient Quantity")
            return redirect(url_for('user.user_viewcart'))
        print("llllllllllllllllllllllllll")
        for r in res:
            pid=r['products_id']
            qty=r['qty']
            amount=r['amount']
            # Update the product quantity in the products table
            update_query = "UPDATE products SET qty=qty-'%s' WHERE products_id='%s'" % (qty, pid)
            print(update_query)
            update(update_query)



        e="update order_master set status='paid',details_id='%s' where omid='%s'"%(did,id)
        update(e)
        return redirect(url_for('user.payment_completed'))
    return render_template('user_make_payment.html',data=data,amount=amount)




@user.route('/payment_completed',methods=['get','post'])
def payment_completed():
    
    return render_template('payment_completed.html')



@user.route('/user_my_booking', methods=['GET', 'POST'])
def user_my_booking():
    data = {}

    # Fetch orders
    query = """
        SELECT *, order_details.amount AS oamount, order_details.qty AS odqty 
        FROM order_master 
        INNER JOIN order_details USING(omid) 
        INNER JOIN products USING(products_id) 
        INNER JOIN category USING(category_id) 
        WHERE order_master.user_id='%s' AND status!='pending'
    """ % (session['uid'])
    
    orders = select(query)

    for order in orders:
        try:
            # Convert order date to datetime object and calculate expected delivery date
            order_date = datetime.strptime(order['date'], "%Y-%m-%d")  
            expected_delivery = order_date + timedelta(days=2)  
            order['expected_delivery'] = expected_delivery.strftime("%Y-%m-%d")  
        except Exception as e:
            order['expected_delivery'] = "Invalid Date"  # Handle incorrect dates

    data['view'] = orders

    return render_template('user_my_booking.html', data=data)




@user.route('/user_viewcart',methods=['get','post'])
def user_viewcart():
    data={}

    if 'action' in request.args:
        action=request.args['action']
        id=request.args['id']
    else:
        action=None
    if action=="delete":
        qq="select * from order_details where od_id='%s'"%(id)
        res=select(qq)
        if res:
            ordermasterid=res[0]['omid']
            
            se="delete from order_details where od_id='%s'"%(id)
            delete(se)
            ss="update order_master set total=total-'%s' where omid='%s'"%(res[0]['amount'],ordermasterid)
            update(ss)
        flash("Your Category Deleted  successfull ! ")
        return redirect(url_for('user.user_viewcart'))
    

    o="select *,order_details.amount as oamount,order_details.qty as odqty from order_master inner join order_details using(omid) inner join products using(products_id) inner join category using(category_id) where order_master.user_id='%s' and status='pending'"%(session['uid'])
    res=select(o)
    if res:
        data['total']=res[0]['total']
        data['omid']=res[0]['omid']
    data['view']=res
    
    
    
    return render_template('user_view_cart.html',data=data)




@user.route('/user_view_rating')
def user_view_rating():
    data = {}
    doctor_id=request.args['doctor_id']
    # Check if the user is logged in by verifying if 'lid' is in session
    if 'lid' not in session:
        # If not logged in, redirect to the login page with an optional message
        return redirect(url_for('public.login', message="Please log in to access the shop."))

    else:
        # Query to fetch ratings and doctor details
        a = "SELECT * FROM ratings INNER JOIN doctors USING(doctor_id) where doctor_id='%s'"%(doctor_id)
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
    return render_template("user_view_ratings.html", data=data)




@user.route('/user_adddeliverydetails', methods=['GET', 'POST'])
def user_adddeliverydetails():
    data = {}
    omid = request.args['omid']
    amount = request.args['amount']
    q="select * from delivery_details where user_id='%s'"%(session['uid'])
    res=select(q)
    
    data['addresses']=res
    data['omid']=omid
    data['amount']=amount

    if "submit" in request.form:
        name = request.form['name']
        address = request.form['address']
        city = request.form['city']
        state = request.form['state']
        zipcode = request.form['zipcode']
        phone = request.form['phone']

        q = "INSERT INTO delivery_details VALUES (NULL, '%s', '%s', '%s', '%s', '%s', '%s', '%s')" % (session['uid'], name, address, city, state, zipcode, phone)
        id=insert(q)
        
        flash("Your Delivery Details Added Successfully !")
        return redirect(url_for('user.user_makepayment', id=id,omid=omid, amount=amount))
    
    


    return render_template("user_adddeliverydetails.html", data=data)
    