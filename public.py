from flask import *
from database import *
# import bcrypt


import smtplib      
from email.mime.text import MIMEText
from flask_mail import Mail
import random
# import bcrypt


from werkzeug.utils import secure_filename
public=Blueprint('public',__name__)



@public.route('/')
def home():
	return render_template("home.html")

@public.route('/index.html')
def home2():
	return render_template("index.html")


# @public.route('/login',methods=['get','post'])
# def login():
# 	if 'submit'	in request.form:
# 		usname=request.form['username']
# 		pswd=request.form['password']
# 		# print(usname,pswd)
# 		q="SELECT * FROM login WHERE username='%s' AND password='%s'"%(usname,pswd)
# 		res=select(q)
# 		if res:
# 			session['lid']=res[0]['login_id']
# 			if res[0]['user_type']=='admin':
				
# 				return redirect(url_for('admin.adminhome'))

# 			elif res[0]['user_type']=='doctor':
# 				q="select * from doctors where login_id='%s'"%(session['lid'])
# 				res=select(q)
# 				session['doctor_id']=res[0]['doctor_id']

# 				return redirect(url_for('doctor.dr_home'))

# 			elif res[0]['user_type']=='user':
# 				q="select * from users where login_id='%s'"%(session['lid'])
# 				res=select(q)
# 				session['user_id']=res[0]['user_id']


# 				return redirect(url_for('user.us_home'))
# 	return render_template("login.html")


@public.route('/login', methods=['get', 'post'])
def login():
    if 'submit' in request.form:
        usname = request.form['username']
        pswd = request.form['password']
        # print(usname, pswd)
        q = "SELECT * FROM login WHERE BINARY  username='%s' AND password='%s'" % (usname, pswd)
        res = select(q)
        if res:
            session['lid'] = res[0]['login_id']
            if res[0]['user_type'] == 'admin':
                # return redirect(url_for('admin.adminhome'))
                return render_template('toaster.html', message='Successfully logged in as Admin', location='/adminhome')


            elif res[0]['user_type'] == 'doctor':
                q = "SELECT * FROM doctors WHERE login_id='%s'" % (session['lid'])
                res = select(q)
                session['doctor_id'] = res[0]['doctor_id']
                session['name'] = res[0]['first_name']
                session['image'] = res[0]['doctor_image']
                # flash("Welcome Back To Doctors Home")
                # return redirect(url_for('doctor.dr_home'))
                return render_template('toaster.html', message='Successfully logged in as Doctor', location='/dr_home')


            elif res[0]['user_type'] == 'user':
                q = "SELECT * FROM users WHERE login_id='%s'" % (session['lid'])
                res = select(q)
                session['user_id'] = res[0]['user_id']
                session['name'] = res[0]['first_name']
                session['uid'] = res[0]['user_id']
                # flash("Welcome Back To Users Home")
                # return redirect(url_for('user.us_home'))
                return render_template('toaster.html', message='Successfully logged in as Users', location='/us_home')


            elif res[0]['user_type'] == 'pharmacy':
                q = "SELECT * FROM pharmacy WHERE login_id='%s'" % (session['lid'])
                res = select(q)
                session['seller_id'] = res[0]['seller_id']
                session['sid'] = res[0]['seller_id']
                session['name'] = res[0]['pharmacy_name']
                # flash("Welcome Back To Pharmacy Home")
                # return redirect(url_for('pharmacy.pharmacy_home'))
                return render_template('toaster.html', message='Successfully logged in as Pharmasist', location='/pharmacy_home')

            
            else:
                # flash("Invalid Username And Password")
                # return redirect(url_for('public.login'))
                return render_template('toaster.html', message='Invalid Username And Password', location='/login')

        else:
            # flash("Invalid Username And Password")
            # return redirect(url_for('public.login'))
            return render_template('toaster.html', message='Invalid Username And Password', location='/login')


    return render_template("login.html")
import uuid
@public.route('/dr_register', methods=['get', 'post'])
def dr_register():
    if 'submit' in request.form:
        fname = request.form['first_name']
        lname = request.form['last_name']
        hname = request.form['housename']
        plc = request.form['place']
        
        phn = request.form['phone']
        image = request.files['image']
        path = "static/" + str(uuid.uuid4()) + image.filename
        image.save(path)
        
        duname = request.form['email']
        pswd = request.form['password']
        
        # Hash the password using bcrypt
        # hashed_password = bcrypt.hashpw(pswd.encode('utf-8'), bcrypt.gensalt())

        qc = "select * from login where username='%s'" % (duname)
        res = select(qc)
        
        if res:
            return "<script>alert('Username already in use');window.location='/login';</script>"

        else:
            # Insert the hashed password into the login table
            a = "insert into login values(null, '%s', '%s', 'pending')" % (duname, pswd)
            id = insert(a)

            # Insert into the doctors table
            b = "insert into doctors values(null, '%s', '%s', '%s', '%s', '%s', '%s', '%s','pending','%s')" % (id, fname, lname, hname, plc, phn, duname,path)
            insert(b)
            # flash("Your Registation has been successfull ! Thanks For Joining With Us")

            # return redirect(url_for('public.login'))
            return render_template('toaster.html', message='Your Registation has been successfull ! Thanks For Joining With Us', location='/login')

    
    return render_template("dr_register.html")




@public.route('/user_register', methods=['get', 'post'])
def user_register():
    if 'submit' in request.form:
        fname = request.form['first_name']
        lname = request.form['last_name']
        hname = request.form['house_name']
        plc = request.form['place']
        phone = request.form['phn']
        # mail = request.form['email']
        uuname = request.form['email']
        pswd = request.form['password']

        # Check if the username or password already exists
        qc = "select * from login where username='%s'" % (uuname)
        res = select(qc)

        if res:
            return "<script>alert('Username already in use');window.location='/login';</script>"

        else:
            # Hash the password using bcrypt
            # hashed_password = bcrypt.hashpw(pswd.encode('utf-8'), bcrypt.gensalt())
            
            # Insert the user into the login table with the hashed password
            c = "insert into login values(null, '%s', '%s', 'user')" % (uuname, pswd)
            id = insert(c)

            # Insert user details into the users table
            d = "insert into users values(null, '%s', '%s', '%s', '%s', '%s', '%s', '%s')" % (id, fname, lname, hname, plc, phone, uuname)
            insert(d)
            # flash("Your Registation has been successfull ! Thanks For Joining With Us")

            # return redirect(url_for('public.login'))
            return render_template('toaster.html', message='Your Registation has been successfull ! Thanks For Joining With Us', location='/login')

    
    return render_template("user_register.html")

# @public.route('/dr_register',methods=['get','post'])
# def dr_register():
# 	if 'submit' in request.form:
# 		fname=request.form['first_name']
# 		lname=request.form['last_name']
# 		hname=request.form['housename']
# 		plc=request.form['place']
# 		lndmrk=request.form['landmark']
# 		eductn=request.form['qualification']
# 		phn=request.form['phone']
# 		mail=request.form['email']
		
# 		duname=request.form['username']
# 		pswd=request.form['password']
# 		qc="select * from login where username='%s' or password='%s'"%(duname,pswd)
# 		res=select(qc)
# 		if res:
# 			flash("user name or password already in use")
# 		else:

# 			a="insert into login values(null,'%s','%s','pending')"%(duname,pswd)
# 			id=insert(a)

# 			b="insert into doctors values(null,'%s','%s','%s','%s','%s','%s','%s','%s','%s','pending')"%(id,fname,lname,hname,plc,lndmrk,eductn,phn,mail)
# 			insert(b)
# 			return redirect(url_for('public.login'))
# 	return render_template("dr_register.html")

# @public.route('/user_register',methods=['get','post'])
# def user_register():
# 	if 'submit' in request.form:
# 		fname=request.form['first_name']
# 		lname=request.form['last_name']
# 		hname=request.form['house_name']
# 		plc=request.form['place']
# 		phone=request.form['phn']
# 		mail=request.form['email']
# 		uuname=request.form['username']
# 		pswd=request.form['password']
# 		qc="select * from login where username='%s' or password='%s'"%(uuname,pswd)
# 		res=select(qc)
# 		if res:
# 			flash("user name or password already in use")
# 		else:

# 			c="insert into login values(null,'%s','%s','user')"%(uuname,pswd)
# 			id=insert(c)

# 			d="insert into users values(null,'%s','%s','%s','%s','%s','%s','%s')"%(id,fname,lname,hname,plc,phone,mail)
# 			insert(d)
# 			return redirect(url_for('public.login'))
# 	return render_template("user_register.html")





@public.route('/forgot_password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        # Generate OTP
        otp = random.randint(1000, 9999)
        session['otp'] = otp
        uname = request.form['uname']
        email = request.form['email']
        
        # Query to get user information from the login table
        quname = "SELECT * FROM `login` WHERE `username`='%s'" % (uname)
        res = select(quname)
        
        if res:
            if res[0]['usertype'] == 'doctor':
                qemail = "SELECT email, login_id FROM `doctor` WHERE `email`='%s'" % (email)
                res_email = select(qemail)
                
                if res_email:
                    session['lid'] = res_email[0]['login_id']
                    msg_body = f"Your OTP for password change is {otp}."
                    print("yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy")
                    # Set up the email content
                    msg = MIMEText(msg_body)
                    msg['Subject'] = 'Health Care Department'
                    msg['To'] = res_email[0]['email']
                    msg['From'] = 'krishnapriyacg4@gmail.com'

                    try:
                        # Connect to Gmail's SMTP server
                        gmail = smtplib.SMTP('smtp.gmail.com', 587)
                        gmail.ehlo()
                        gmail.starttls()
                        gmail.login('krishnapriyacg4@gmail.com', 'rxkb utau fnvb drkk')  # Ensure this password is correct
                        gmail.send_message(msg)
                        print(f"Email sent successfully to {msg['To']}")

                        # You might want to set a session variable to indicate the email was sent
                        session['rd'] = otp  # Assuming rd is used to store the OTP for later validation
                        return "<script>alert('Email sent successfully');window.location='/enter_otp';</script>"
    
						
	
                        # flash("Email sent successfully.")
                        # return redirect(url_for('public.enter_otp'))  # Adjust the redirect path as necessary

                    except Exception as ex:
                        print("Couldn't send email:", str(ex))
                        return "<script>alert('Error sending email. Please try again..');window.location='/forgot_password';</script>"
                        
                        # flash("Error sending email. Please try again.")
                        # return redirect(url_for('public.forgot_password'))  # Redirect back to the form if email fails
                else:
                    return "<script>alert('Email not found in doctor records..');window.location='/forgot_password';</script>"
        
                    # flash("Email not found in contractor records.")
            elif res[0]['usertype'] == 'user':
                qemail = "SELECT email, login_id FROM `users` WHERE `email`='%s'" % (email)  # Fixed query to use shop table
                res_email = select(qemail)
                
                if res_email:
                    session['lid'] = res_email[0]['login_id']
                    msg_body = f"Your OTP for password change is {otp}."
                    print("yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy")
                    # Set up the email content
                    msg = MIMEText(msg_body)
                    msg['Subject'] = 'Health Care Department'
                    msg['To'] = res_email[0]['email']
                    msg['From'] = 'krishnapriyacg4@gmail.com'

                    try:
                        # Connect to Gmail's SMTP server
                        gmail = smtplib.SMTP('smtp.gmail.com', 587)
                        gmail.ehlo()
                        gmail.starttls()
                        gmail.login('krishnapriyacg4@gmail.com', 'rxkb utau fnvb drkk')  # Ensure this password is correct
                        gmail.send_message(msg)
                        print(f"Email sent successfully to {msg['To']}")

                        # You might want to set a session variable to indicate the email was sent
                        session['rd'] = otp  # Assuming rd is used to store the OTP for later validation
                        return "<script>alert('Email sent successfully');window.location='/enter_otp';</script>"
        
                        # flash("Email sent successfully.")
                        # return redirect(url_for('public.login'))  # Adjust the redirect path as necessary

                    except Exception as ex:
                        print("Couldn't send email:", str(ex))
                        # flash("Error sending email. Please try again.")
                        return "<script>alert('Error sending email. Please try again..');window.location='/forgot_password';</script>"
        
                        # return redirect(url_for('public.forgot_password'))  # Redirect back to the form if email fails
                else:
                    return "<script>alert('Email not found in shop records.');window.location='/forgot_password';</script>"
        
                   
            else:
                return "<script>alert('User invalid');window.location='/forgot_password';</script>"
        else:
            return "<script>alert('User not found.');window.location='/forgot_password';</script>"
        
    
    return render_template('forgot_password.html')


@public.route('/enter_otp', methods=['GET', 'POST'])
def enter_otp():
    print("#############",session['otp'])
    
    if 'et_otp' in request.form:
        otp_v = int(request.form['otp_v'])
        if otp_v == session['otp']:
            return "<script>alert('Successfully Verified..');window.location='/new_password';</script>"
        
            
        else:
            return "<script>alert('Invalid OTP...');window.location='/enter_otp';</script>"
        
    
    return render_template('enter_otp.html')


@public.route('/new_password', methods=['GET', 'POST'])
def new_password():
    # Assuming `session['lid']` is set earlier in the session
    lid = session.get('lid')  # Use session['lid'] to fetch the login ID
    
    if 'new_p' in request.form:
        np = request.form['np']
        cp = request.form['cp']
        
        if np == cp:
            # Hash the password using bcrypt
            # hashed_password = bcrypt.hashpw(np.encode('utf-8'), bcrypt.gensalt())
            
            # Update the password in the database
            lg = "UPDATE `login` SET `password`='%s' WHERE `login_id`='%s'" % (np, lid)
            update(lg)
            return "<script>alert('Password Successfully Changed');window.location='/login';</script>"
        else:
            return "<script>alert('Confirm password mismatched.');window.location='/new_password';</script>"

    return render_template('new_password.html')


@public.route('/pahrmacy_registration', methods=['get', 'post'])
def pahrmacy_registration():
    if 'submit' in request.form:
        fname = request.form['first_name']
        plc = request.form['place']
        eductn = request.form['qualification']
        phn = request.form['phone']
        duname = request.form['username']
        pswd = request.form['password']
        
        # Hash the password using bcrypt
        # hashed_password = bcrypt.hashpw(pswd.encode('utf-8'), bcrypt.gensalt())

        qc = "select * from login where username='%s'" % (duname)
        res = select(qc)
        
        if res:
            return "<script>alert('Username already in use');window.location='/login';</script>"

        else:
            # Insert the hashed password into the login table
            a = "insert into login values(null, '%s', '%s', 'pending')" % (duname, pswd)
            id = insert(a)

            # Insert into the doctors table
            b = "insert into pharmacy values(null, '%s', '%s', '%s', '%s', '%s')" % (id, fname, plc, phn, eductn)
            insert(b)
            # flash("Your Registation has been successfull ! Thanks For Joining With Us")

            # return redirect(url_for('public.login'))
            return render_template('toaster.html', message='Your Registation has been successfull ! Thanks For Joining With Us', location='/login')

    
    return render_template("pahrmacy_registration.html")