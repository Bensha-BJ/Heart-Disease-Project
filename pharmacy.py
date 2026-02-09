from flask import *
from database import *
import uuid
pharmacy=Blueprint('pharmacy',__name__)

@pharmacy.route('/logout')
def logout():
    session.clear()  # Clear the session
    return redirect(url_for('public.home')) 



@pharmacy.route('/pharmacy_home')
def pharmacy_home():
    # if 'pharmacy_id' not in session:
    #     # If not, redirect to the login page with an optional message
    #     return redirect(url_for('public.login', message="Please log in to access the User."))

    # pharmacy_id = session['pharmacy_id']
    return render_template("pharmacy_home.html")




@pharmacy.route('/seller_manage_product',methods=['get','post'])
def seller_manage_product():
    data={}
    d="select * from products inner join category using(category_id) where seller_id='%s'"%(session['sid'])
    data['view']=select(d)
    s="select * from category"
    data['cat']=select(s)
    if 'submit' in request.form:
        cat_id=request.form['cat_id']
        pname=request.form['pname']
        desc=request.form['desc']
        amount=request.form['amount']
        image=request.files['image']
        path="static/image/"+str(uuid.uuid4())+image.filename
        image.save(path)
        qty=request.form['qty']
        d="insert into products values(null,'%s','%s','%s','%s','%s','%s','%s')"%(cat_id,pname,desc,amount,path,qty,session['sid'])
        insert(d)
        flash("Your Product Add has been successfull ! ")
        return redirect(url_for('pharmacy.seller_manage_product'))
    if 'action' in request.args:
        action=request.args['action']
        pid=request.args['id']
    else:
        action=None
    if action=='delete':
        d="delete from products where products_id='%s'"%(pid)
        delete(d)
        flash("Your Category Deleted  successfull ! ")
        return redirect(url_for('pharmacy.seller_manage_product'))
    if action == "update":
        r = "select * from products where products_id='%s'" % (pid)
        res = select(r)
        data['upproducts'] = res

    if 'update' in request.form:
        amount = request.form['amount']
        qty=request.form['qty']
        desc=request.form['desc']
        # date_time=request.form['date_time']
        q = "update products set amount='%s',qty='%s',`desc`='%s' where products_id='%s'" % (amount, qty,desc,pid)
        print(q)
        update(q)
        return redirect(url_for('pharmacy.seller_manage_product'))
        


    return render_template('seller_manage_product.html',data=data)


@pharmacy.route('/seller_view_order',methods=['get','post'])
def seller_view_order():
    data={}
    o="select *,order_details.amount as oamount,order_details.qty as odqty from order_master inner join order_details using(omid) inner join products using(products_id) inner join category using(category_id) where products.seller_id='%s' and status !='pending'"%(session['sid'])
    data['user_order']=select(o)
    
    # d1="select *,`shop_order`.qty as o_qty from `shop_order` inner join products on products.products_id=`shop_order`.product_id inner join category using(category_id) inner join shop using(shop_id) where seller_id='%s'"%(session['sid'])
    # data['shop_order']=select(d1)
    if 'action' in request.args:
        action=request.args['action']
        id=request.args['id']
    else:
        action=None
    if action=='dispatched':
        d="update `order_master` set status='Dispatched' where omid='%s'"%(id)
        update(d)
        flash("Order Dispatched successfull ! ")
        return redirect(url_for('pharmacy.seller_view_order'))
    if action=='delivered':
        d="update `order_master` set status='Delivered' where omid='%s'"%(id)
        update(d)
        flash("Order Delivered successfull ! ")
        return redirect(url_for('pharmacy.seller_view_order'))
   
    return render_template('seller_view_order.html',data=data)

