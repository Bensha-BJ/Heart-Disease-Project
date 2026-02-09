/*
SQLyog Community v13.1.6 (64 bit)
MySQL - 5.7.9 : Database - python_core_heart_disease_jpm
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`python_core_heart_disease_jpm` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `python_core_heart_disease_jpm`;

/*Table structure for table `bookings` */

DROP TABLE IF EXISTS `bookings`;

CREATE TABLE `bookings` (
  `booking_id` int(50) NOT NULL AUTO_INCREMENT,
  `user_id` int(50) DEFAULT NULL,
  `consulting_id` int(50) DEFAULT NULL,
  `date_time` varchar(50) DEFAULT NULL,
  `book_date` varchar(50) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`booking_id`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

/*Data for the table `bookings` */

insert  into `bookings`(`booking_id`,`user_id`,`consulting_id`,`date_time`,`book_date`,`status`) values 
(8,12,13,'230','2025-05-07','pending');

/*Table structure for table `category` */

DROP TABLE IF EXISTS `category`;

CREATE TABLE `category` (
  `category_id` int(11) NOT NULL AUTO_INCREMENT,
  `category` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`category_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=latin1;

/*Data for the table `category` */

insert  into `category`(`category_id`,`category`) values 
(1,'skin care'),
(2,'body care');

/*Table structure for table `chat` */

DROP TABLE IF EXISTS `chat`;

CREATE TABLE `chat` (
  `chat_id` int(50) NOT NULL AUTO_INCREMENT,
  `sender_id` int(50) DEFAULT NULL,
  `sender_type` varchar(25) DEFAULT NULL,
  `receiver_id` int(50) DEFAULT NULL,
  `receiver_type` varchar(50) DEFAULT NULL,
  `message` varchar(500) DEFAULT NULL,
  `date_time` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`chat_id`)
) ENGINE=MyISAM AUTO_INCREMENT=21 DEFAULT CHARSET=latin1;

/*Data for the table `chat` */

insert  into `chat`(`chat_id`,`sender_id`,`sender_type`,`receiver_id`,`receiver_type`,`message`,`date_time`) values 
(1,6,'user',3,'doctor','hi','2023-05-29 10:45:30'),
(2,6,'user',3,'doctor','hi','2023-05-29 10:48:51'),
(3,6,'user',3,'doctor','hi','2023-05-29 10:49:53'),
(4,6,'user',3,'doctor','hii','2023-05-29 10:58:46'),
(5,3,'user',6,'doctor','hii','2023-05-29 10:59:21'),
(6,5,'doctor',4,'user','hello','2023-05-29 11:19:29'),
(7,5,'doctor',4,'user','hii','2023-05-29 11:24:46'),
(8,5,'doctor',4,'user','hello','2023-05-29 11:26:01'),
(9,11,'user',6,'doctor','hii','2023-05-29 13:52:20'),
(10,11,'doctor',4,'user','hi','2023-05-29 13:52:50'),
(11,11,'doctor',6,'user','hello','2023-05-29 13:53:03'),
(12,15,'doctor',16,'user','hello','2023-06-06 17:15:19'),
(13,16,'user',15,'doctor','hello','2023-06-06 17:15:45'),
(14,15,'doctor',16,'user','Goodmorng','2023-08-22 22:53:17'),
(15,26,'user',9,'doctor','HAI','2025-03-01 11:19:35'),
(16,9,'doctor',26,'user','HAI','2025-03-01 11:22:02'),
(17,30,'user',29,'doctor','hai doctor shemmeem','2025-03-03 23:43:29'),
(18,29,'doctor',30,'user','hai','2025-03-04 00:44:17'),
(19,29,'doctor',30,'user','how are you','2025-03-04 00:45:13'),
(20,36,'user',29,'doctor','hai','2025-03-09 20:14:01');

/*Table structure for table `complaints` */

DROP TABLE IF EXISTS `complaints`;

CREATE TABLE `complaints` (
  `complaint_id` int(50) NOT NULL AUTO_INCREMENT,
  `user_id` int(50) DEFAULT NULL,
  `complaint` varchar(500) DEFAULT NULL,
  `reply` varchar(500) DEFAULT NULL,
  `date_time` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`complaint_id`)
) ENGINE=MyISAM AUTO_INCREMENT=10 DEFAULT CHARSET=latin1;

/*Data for the table `complaints` */

insert  into `complaints`(`complaint_id`,`user_id`,`complaint`,`reply`,`date_time`) values 
(1,1,'Appoinment delayed.','Sorry for the inconvenience. ','12/5/23 10'),
(2,2,'Payment failed.','Sorry to hear that, we will check it.','2023-05-28T20:49'),
(3,3,'Payment failed.','dkjjhEWJFWHJEFHE','2023-08-22 10:11'),
(6,7,'asxasbha,','pending','2025-03-03'),
(7,7,'saxas','pending','2025-03-03'),
(8,11,'gvgvghg','pending','2025-03-09'),
(9,12,'hai','pending','2025-05-07');

/*Table structure for table `consulting_times` */

DROP TABLE IF EXISTS `consulting_times`;

CREATE TABLE `consulting_times` (
  `consulting_id` int(50) NOT NULL AUTO_INCREMENT,
  `doctor_id` int(50) DEFAULT NULL,
  `day` varchar(10) DEFAULT NULL,
  `start_time` varchar(50) DEFAULT NULL,
  `end_time` varchar(50) DEFAULT NULL,
  `date_time` varchar(50) DEFAULT NULL,
  `con_status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`consulting_id`)
) ENGINE=MyISAM AUTO_INCREMENT=15 DEFAULT CHARSET=latin1;

/*Data for the table `consulting_times` */

insert  into `consulting_times`(`consulting_id`,`doctor_id`,`day`,`start_time`,`end_time`,`date_time`,`con_status`) values 
(1,9,'2025-03-19','02:01','02:16','2025-03-19','booked'),
(2,9,'2025-03-19','03:02','03:17','2025-03-19','booked'),
(3,9,'2025-03-19','05:02','05:17','2025-03-19','booked'),
(4,9,'2025-03-20','07:02','07:17','2025-03-19','booked'),
(5,9,'2025-03-20','08:09','08:24','2025-03-19','pending'),
(6,12,'2025-05-02','11:44','11:59','2025-04-04','pending'),
(8,13,'2025-04-04','11:57','14:12','2025-04-04','pending'),
(9,14,'2025-05-02','08:00','11:20','2025-04-29','pending'),
(10,12,'2025-05-09','12:56','13:11','2025-04-30','booked'),
(11,12,'2025-05-10','03:56','07:11','2025-04-30','pending'),
(12,12,'2025-05-09','01:57','07:12','2025-04-30','pending'),
(13,12,'2025-05-07','13:20','15:46','2025-05-07','booked'),
(14,12,'2025-05-09','12:22','13:36','2025-05-07','pending');

/*Table structure for table `delivery_details` */

DROP TABLE IF EXISTS `delivery_details`;

CREATE TABLE `delivery_details` (
  `details_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `name` varchar(100) DEFAULT NULL,
  `address` varchar(100) DEFAULT NULL,
  `city` varchar(100) DEFAULT NULL,
  `state` varchar(100) DEFAULT NULL,
  `zipcode` varchar(8) DEFAULT NULL,
  `phone` varchar(11) DEFAULT NULL,
  PRIMARY KEY (`details_id`)
) ENGINE=MyISAM AUTO_INCREMENT=6 DEFAULT CHARSET=latin1;

/*Data for the table `delivery_details` */

insert  into `delivery_details`(`details_id`,`user_id`,`name`,`address`,`city`,`state`,`zipcode`,`phone`) values 
(1,12,'hhh','wdbcwhi','wdhcv','cdhb','876555','9876788888'),
(2,12,'hkjh','kjhkwjhdf','kjf','ekfh','987788','8777777777'),
(3,12,'khgh','cshfi','qdvf','fvjh','876777','7655778888'),
(4,12,'eghg','fkjh','vfkjb','vkdjfvb','987678','9876777777'),
(5,12,'vbkj','kejfb','fikfbeh','biher','777777','7655667777');

/*Table structure for table `doctors` */

DROP TABLE IF EXISTS `doctors`;

CREATE TABLE `doctors` (
  `doctor_id` int(50) NOT NULL AUTO_INCREMENT,
  `login_id` int(50) DEFAULT NULL,
  `first_name` varchar(25) DEFAULT NULL,
  `last_name` varchar(25) DEFAULT NULL,
  `house_name` varchar(50) DEFAULT NULL,
  `place` varchar(15) DEFAULT NULL,
  `phone` varchar(10) DEFAULT NULL,
  `email` varchar(50) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  `doctor_image` varchar(1000) DEFAULT NULL,
  PRIMARY KEY (`doctor_id`)
) ENGINE=MyISAM AUTO_INCREMENT=15 DEFAULT CHARSET=latin1;

/*Data for the table `doctors` */

insert  into `doctors`(`doctor_id`,`login_id`,`first_name`,`last_name`,`house_name`,`place`,`phone`,`email`,`status`,`doctor_image`) values 
(9,29,'shemeena','shajahan','shemems house','kollam','6485454848','SS@gmail.com','accepted','static/502461c0-5e1f-4146-9203-954a3d8fc280images (22).jpg'),
(12,43,'Kripa','soman','kripy house','kollam','7894561230','krip2312@gmail.com','accepted','static/502461c0-5e1f-4146-9203-954a3d8fc280images (22).jpg'),
(13,44,'ben','james','bijos','kochi','6789368498','ben13@gmail.com','accepted','static/502461c0-5e1f-4146-9203-954a3d8fc280images (22).jpg'),
(14,46,'dkjfb','dkjvb','dkjfvb','ekjb','9876788765','akash.edva@gmail.com','pending','static/6a568a7d-90e2-4c26-9591-9b169d478125Screenshot 2025-03-31 191012.png');

/*Table structure for table `fee` */

DROP TABLE IF EXISTS `fee`;

CREATE TABLE `fee` (
  `fee_id` int(50) NOT NULL AUTO_INCREMENT,
  `doctor_id` int(50) DEFAULT NULL,
  `amount` varchar(50) DEFAULT NULL,
  `date_time` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`fee_id`)
) ENGINE=MyISAM AUTO_INCREMENT=20 DEFAULT CHARSET=latin1;

/*Data for the table `fee` */

insert  into `fee`(`fee_id`,`doctor_id`,`amount`,`date_time`) values 
(19,14,'210','2025-05-07'),
(18,13,'200','2025-05-07'),
(17,12,'230','2025-05-07');

/*Table structure for table `history` */

DROP TABLE IF EXISTS `history`;

CREATE TABLE `history` (
  `history_id` int(50) NOT NULL AUTO_INCREMENT,
  `user_id` int(50) DEFAULT NULL,
  `result` varchar(50) DEFAULT NULL,
  `date` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`history_id`)
) ENGINE=MyISAM AUTO_INCREMENT=37 DEFAULT CHARSET=latin1;

/*Data for the table `history` */

insert  into `history`(`history_id`,`user_id`,`result`,`date`) values 
(36,6,'Healthy Heart Condition','2024-02-23'),
(35,6,'Healthy Heart Condition','2024-02-23'),
(34,5,'[1]','2023-10-31');

/*Table structure for table `input_test` */

DROP TABLE IF EXISTS `input_test`;

CREATE TABLE `input_test` (
  `test_id` int(100) NOT NULL AUTO_INCREMENT,
  `user_id` int(100) DEFAULT NULL,
  `age` varchar(100) DEFAULT NULL,
  `sex` varchar(100) DEFAULT NULL,
  `pain` varchar(100) DEFAULT NULL,
  `bp` varchar(100) DEFAULT NULL,
  `cholesterol` varchar(100) DEFAULT NULL,
  `sugar` varchar(100) DEFAULT NULL,
  `angina` varchar(100) DEFAULT NULL,
  `output` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`test_id`)
) ENGINE=MyISAM AUTO_INCREMENT=47 DEFAULT CHARSET=latin1;

/*Data for the table `input_test` */

insert  into `input_test`(`test_id`,`user_id`,`age`,`sex`,`pain`,`bp`,`cholesterol`,`sugar`,`angina`,`output`) values 
(46,6,'21','1','1','70','100','80','1','Healthy Heart Condition'),
(45,6,'21','1','1','70','120','80','1','Healthy Heart Condition'),
(44,5,'25','0','2','25','5','3','0','[1]');

/*Table structure for table `login` */

DROP TABLE IF EXISTS `login`;

CREATE TABLE `login` (
  `login_id` int(50) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) DEFAULT NULL,
  `password` varchar(1000) DEFAULT NULL,
  `user_type` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`login_id`)
) ENGINE=MyISAM AUTO_INCREMENT=49 DEFAULT CHARSET=latin1;

/*Data for the table `login` */

insert  into `login`(`login_id`,`username`,`password`,`user_type`) values 
(47,'dvjfdb@dfvd.dbb','Aklvmd@12222','user'),
(48,'hbvh@wdcbhj.scs','Jajjjs@12354','pending'),
(38,'admin','admin','admin'),
(39,'Ss12326@gmail.com','Ss12326','pharmacy'),
(40,'Sarnthos123@gmail.com','Sarnthos123','pending'),
(41,'Sandheep123@gmail.com','Sandheep123','user'),
(43,'Krip2312@gmail.com','Krip2312','doctor'),
(44,'ben13@gmail.com','Ben23456','doctor'),
(45,'sumithps1234@gmail.com','Sumithps1234','user'),
(46,'akash.edva@gmail.com','Akash@1234567','doctor');

/*Table structure for table `order` */

DROP TABLE IF EXISTS `order`;

CREATE TABLE `order` (
  `order_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `product_id` int(11) DEFAULT NULL,
  `qty` varchar(100) DEFAULT NULL,
  `total` varchar(100) DEFAULT NULL,
  `date` varchar(100) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`order_id`)
) ENGINE=MyISAM DEFAULT CHARSET=latin1;

/*Data for the table `order` */

/*Table structure for table `order_details` */

DROP TABLE IF EXISTS `order_details`;

CREATE TABLE `order_details` (
  `od_id` int(11) NOT NULL AUTO_INCREMENT,
  `omid` int(11) DEFAULT NULL,
  `products_id` int(11) DEFAULT NULL,
  `qty` varchar(100) DEFAULT NULL,
  `amount` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`od_id`)
) ENGINE=MyISAM AUTO_INCREMENT=21 DEFAULT CHARSET=latin1;

/*Data for the table `order_details` */

insert  into `order_details`(`od_id`,`omid`,`products_id`,`qty`,`amount`) values 
(1,1,1,'2','500.00'),
(2,1,3,'1','500'),
(3,2,4,'1','400'),
(4,3,1,'1','250'),
(5,4,3,'1','500'),
(6,5,4,'1','400'),
(7,6,1,'2','500'),
(11,8,3,'1','500'),
(10,7,3,'1','500'),
(12,9,3,'3','1500'),
(13,10,4,'1','400'),
(14,11,1,'2','500.00'),
(15,11,3,'1','500'),
(16,12,4,'3','1200.00'),
(17,13,4,'2','800.00'),
(18,14,5,'1','200'),
(19,15,5,'1','200'),
(20,16,1,'1','250');

/*Table structure for table `order_master` */

DROP TABLE IF EXISTS `order_master`;

CREATE TABLE `order_master` (
  `omid` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `details_id` int(11) DEFAULT NULL,
  `total` varchar(100) DEFAULT NULL,
  `date` varchar(100) DEFAULT NULL,
  `status` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`omid`)
) ENGINE=MyISAM AUTO_INCREMENT=17 DEFAULT CHARSET=latin1;

/*Data for the table `order_master` */

insert  into `order_master`(`omid`,`user_id`,`details_id`,`total`,`date`,`status`) values 
(1,12,NULL,'1000','2025-04-04','paid'),
(2,12,NULL,'400','2025-04-04','paid'),
(3,13,NULL,'250','2025-04-30','paid'),
(4,13,NULL,'500','2025-04-30','paid'),
(5,13,NULL,'400','2025-04-30','Delivered'),
(6,13,NULL,'500','2025-04-30','pending'),
(7,12,NULL,'500','2025-05-07','Delivered'),
(8,12,NULL,'500','2025-05-07','paid'),
(10,12,NULL,'400','2025-05-16','paid'),
(11,12,NULL,'1000','2025-05-16','paid'),
(12,12,NULL,'1200.00','2025-05-16','paid'),
(13,12,NULL,'800.00','2025-05-16','paid'),
(14,12,NULL,'200','2025-05-16','paid'),
(15,12,1,'200','2025-05-16','paid'),
(16,12,5,'250','2025-05-16','paid');

/*Table structure for table `payments` */

DROP TABLE IF EXISTS `payments`;

CREATE TABLE `payments` (
  `payment_id` int(50) NOT NULL AUTO_INCREMENT,
  `booking_id` int(50) DEFAULT NULL,
  `date_time` varchar(50) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`payment_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `payments` */

insert  into `payments`(`payment_id`,`booking_id`,`date_time`,`status`) values 
(1,2,'2023-06-03T13:00','pending');

/*Table structure for table `pharmacy` */

DROP TABLE IF EXISTS `pharmacy`;

CREATE TABLE `pharmacy` (
  `seller_id` int(11) NOT NULL AUTO_INCREMENT,
  `login_id` int(11) DEFAULT NULL,
  `pharmacy_name` varchar(100) DEFAULT NULL,
  `pharmacy_place` varchar(100) DEFAULT NULL,
  `pharmacy_phone` varchar(100) DEFAULT NULL,
  `pharmacy_reg_no` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`seller_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=latin1;

/*Data for the table `pharmacy` */

insert  into `pharmacy`(`seller_id`,`login_id`,`pharmacy_name`,`pharmacy_place`,`pharmacy_phone`,`pharmacy_reg_no`) values 
(1,39,'snehatheeram','kochi','9874561230','585jshdsbh'),
(2,40,'sarnthos','sa','9874561230','7nsbxhsv'),
(3,48,'kh','khhjk','9997976868','kjhk');

/*Table structure for table `prediction` */

DROP TABLE IF EXISTS `prediction`;

CREATE TABLE `prediction` (
  `prediction_id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) DEFAULT NULL,
  `ecg_img` varchar(1000) DEFAULT NULL,
  `val` varchar(100) DEFAULT NULL,
  `ecg_result` varchar(1000) DEFAULT NULL,
  `plot_image_path` varchar(10000) DEFAULT NULL,
  `date` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`prediction_id`)
) ENGINE=InnoDB AUTO_INCREMENT=63 DEFAULT CHARSET=latin1;

/*Data for the table `prediction` */

insert  into `prediction`(`prediction_id`,`user_id`,`ecg_img`,`val`,`ecg_result`,`plot_image_path`,`date`) values 
(20,5,'static/uploads/3d921b7d-ab03-47ba-8a31-c9b24b63f1c0V11.png','Ventricular','The presence of ventricular arrhythmias, which are abnormal heart rhythms originating from the lower chambers (ventricles) of the heart. Examples include ventricular tachycardia or ventricular fibrillation.',NULL,'2023-10-30'),
(21,5,'static/uploads/95a98e74-906a-41ba-a17f-400efbdf91baS38.png','Supraventricular','This can refer to various supraventricular arrhythmias, which are abnormal heart rhythms originating from the upper chambers (atria) of the heart. Examples include atrial tachycardia or atrial flutter.',NULL,'2023-10-30'),
(22,5,'static/uploads/0410dc62-e33b-4432-a915-9026a1834836V7.png','Ventricular','The presence of ventricular arrhythmias, which are abnormal heart rhythms originating from the lower chambers (ventricles) of the heart. Examples include ventricular tachycardia or ventricular fibrillation.',NULL,'2023-10-30'),
(23,5,'static/uploads/7422b8fb-2f8e-49f2-8717-4230ed2a0de1S66.png','Supraventricular','This can refer to various supraventricular arrhythmias, which are abnormal heart rhythms originating from the upper chambers (atria) of the heart. Examples include atrial tachycardia or atrial flutter.',NULL,'2023-10-30'),
(24,5,'static/uploads/ab777955-078d-4e02-b0b4-03430a3a1861S38.png','Supraventricular','This can refer to various supraventricular arrhythmias, which are abnormal heart rhythms originating from the upper chambers (atria) of the heart. Examples include atrial tachycardia or atrial flutter.',NULL,'2023-10-30'),
(25,6,'static/uploads/1a3e206f-42c3-4219-a9bd-b76d8a2de893F0.png','Fibrillation','The presence of atrial fibrillation, which is a rapid and irregular beating of the hearts upper chambers . Atrial fibrillation can lead to an increased risk of stroke and other complications.',NULL,'2024-03-23'),
(26,6,'static/uploads/dc69a511-7b8e-4db6-b8ed-81cf99ae0473M0.png','Myocardial Infarction','ECG patterns associated with acute myocardial infarction or heart attack. It indicates the presence of abnormalities in the ECG resulting from a blockage in the coronary arteries, which leads to inadequate blood supply to the heart muscle.',NULL,'2024-03-23'),
(27,6,'static/uploads/d368e725-9c40-460d-a27e-7e4b935393f3N10007.png','(2, 2)','',NULL,'2025-02-26'),
(28,6,'static/uploads/da66c1be-5827-4a19-b91f-cdb7516e38c2N40.png','(2, 2)','',NULL,'2025-02-27'),
(29,6,'static/uploads/0df67242-61f3-4476-95c0-23433541bd20S38.png','','',NULL,'2025-02-27'),
(30,6,'static/uploads/5fa7d3a7-a3eb-41bb-a655-7b830bc53406F0.png','','',NULL,'2025-02-27'),
(31,6,'static/uploads/8edf905f-0b83-4627-a488-6c0483707438F26.png','Fibrillation','The presence of atrial fibrillation, which is a rapid and irregular beating of the hearts upper chambers. Atrial fibrillation can lead to an increased risk of stroke and other complications.',NULL,'2025-02-27'),
(32,6,'static/uploads/be29c0cf-31ef-4019-81d1-decc0a2af21bQ31.png','Block','The presence of conduction blockages or abnormalities, such as a bundle branch block or AV block. These conditions disrupt the normal electrical conduction in the heart.',NULL,'2025-02-27'),
(33,6,'static/uploads/a09722fd-7a3e-47fd-9f33-24982246c8f1M1.png','Myocardial Infarction','ECG patterns associated with acute myocardial infarction or heart attack. It indicates abnormalities in the ECG resulting from a blockage in the coronary arteries, which leads to inadequate blood supply to the heart muscle.',NULL,'2025-03-01'),
(34,7,'static/uploads/c42599d5-c595-4474-b1c0-63135ecab3e7N17.png','Normal','Normal ECG pattern, indicating a healthy heart without any significant abnormalities. It serves as a reference for comparison with abnormal ECG patterns.',NULL,'2025-03-04'),
(35,7,'static/uploads/f4dfcf87-adbd-4bea-aa7c-932446d0cbc0M0.png','Myocardial Infarction','ECG patterns associated with acute myocardial infarction or heart attack. It indicates abnormalities in the ECG resulting from a blockage in the coronary arteries, which leads to inadequate blood supply to the heart muscle.',NULL,'2025-03-04'),
(36,9,'static/uploads/6be3985f-f4c2-4e12-9235-54be83193a5bM5.png','1','',NULL,'2025-03-06'),
(37,9,'static/uploads/010c5f86-8e7a-4491-bc2c-e1415ea1f959M5.png','','',NULL,'2025-03-06'),
(38,9,'static/uploads/02565c2c-316a-49be-9ecb-3c4b127e2a5aM6.png','Fibrillation','The presence of atrial fibrillation, which is a rapid and irregular beating of the hearts upper chambers . Atrial fibrillation can lead to an increased risk of stroke and other complications.',NULL,'2025-03-06'),
(39,9,'static/uploads/b2f45023-4d38-4895-9e97-644842d70b6eQ33.png','Normal','Normal ECG pattern, indicating a healthy heart without any significant abnormalities. It serves as a reference for comparison with abnormal ECG patterns.',NULL,'2025-03-06'),
(40,9,'static/uploads/de2ed567-f09b-4a7a-b0c5-25de30018d45V55.png','Fibrillation','The presence of atrial fibrillation, which is a rapid and irregular beating of the hearts upper chambers . Atrial fibrillation can lead to an increased risk of stroke and other complications.',NULL,'2025-03-06'),
(41,10,'static/uploads/ce1f50e0-f232-4105-ac80-97cd370102c4V37.png','Myocardial Infarction','ECG patterns associated with acute myocardial infarction or heart attack. It indicates the presence of abnormalities in the ECG resulting from a blockage in the coronary arteries, which leads to inadequate blood supply to the heart muscle.',NULL,'2025-03-07'),
(42,10,'static/uploads/1244c6b4-ec4d-4c58-bad3-7f57bfe84be6Q30.png','Normal','Normal ECG pattern, indicating a healthy heart without any significant abnormalities. It serves as a reference for comparison with abnormal ECG patterns.',NULL,'2025-03-07'),
(43,10,'static/uploads/b5d1f734-1769-47a3-b524-bc7c1ccf4d01_M5.png','Myocardial Infarction','ECG patterns associated with acute myocardial infarction or heart attack.','static/plots/3a7b8ba1-993a-4ca5-bdff-dcb6e1066721_plot.png','2025-03-07'),
(44,10,'static/uploads/547f95a8-7283-427b-8738-75c95ec6adf0_M5.png','Myocardial Infarction','ECG patterns associated with acute myocardial infarction or heart attack.','static/plots/de84c8c7-304a-4628-8ee9-90ae94fc3c65_plot.png','2025-03-07'),
(45,10,'static/uploads/25ce8803-2323-4350-9bc8-680a42b00f46_M6.png','Myocardial Infarction','ECG patterns associated with acute myocardial infarction or heart attack.','static/plots/0d6a02d2-3111-4f42-a1c9-28513574a1ae_plot.png','2025-03-07'),
(46,10,'static/uploads/880798f4-6eab-4490-8f50-109befd58907_Q30.png','Block','The presence of conduction blockages or abnormalities, such as a bundle branch block or AV block.','static/plots/13265807-aef2-4c9c-a58f-635e5bdfca54_plot.png','2025-03-07'),
(47,10,'static/uploads/6ad4b635-6c9b-4ed5-9e41-1815845a2461_S36.png','Supraventricular','Various supraventricular arrhythmias, abnormal heart rhythms originating from the upper chambers (atria).','static/plots/78712230-718f-4510-aefa-8c54a9c603bb_plot.png','2025-03-07'),
(48,10,'static/uploads/773b1c21-d59a-43a3-98a9-7bbebeebc9ff_V37.png','Normal','Normal ECG pattern, indicating a healthy heart without any significant abnormalities.','static/plots/98dea86d-11ce-455a-a695-29db94da451a_plot.png','2025-03-07'),
(49,10,'static/uploads/14742e8b-82b6-444c-8cd2-da7234ba8d61_Q1.png','Block','The presence of conduction blockages or abnormalities, such as a bundle branch block or AV block.','static/plots/a86c61fe-56b7-41db-aefc-3f74421dfd4c_plot.png','2025-03-07'),
(50,10,'static/uploads/10b1f095-811a-49db-a08c-6e2637c68de1_S65.png','Ventricular','The presence of ventricular arrhythmias, abnormal heart rhythms originating from the lower chambers (ventricles).','static/plots/4f235054-796f-4cbe-8e2c-b31334e54c81_plot.png','2025-03-07'),
(51,10,'static/uploads/2a6dcc40-a71e-4b6f-b1f9-c9461f3ee30f_S2169.png','Ventricular','The presence of ventricular arrhythmias, abnormal heart rhythms originating from the lower chambers (ventricles).','static/plots/5aa8720b-c2ba-445f-b030-cd55eada705b_plot.png','2025-03-07'),
(52,10,'static/uploads/4259acb7-f449-4fba-b3ad-089d91593787_V28.png','Ventricular','The presence of ventricular arrhythmias, abnormal heart rhythms originating from the lower chambers (ventricles).','static/plots/d8b81e6e-62f3-42e8-85c7-9b4c289686f2_plot.png','2025-03-07'),
(53,10,'static/uploads/1e71479d-7098-4190-9910-da92a087aacc_V5418.png','Ventricular','The presence of ventricular arrhythmias, abnormal heart rhythms originating from the lower chambers (ventricles).','static/plots/ccef6df5-a01d-4528-82b5-cb5e870c5b45_plot.png','2025-03-07'),
(56,11,'static/uploads/ab45cb25-49c2-4084-9ff5-14dfe8cf519b_F0.png','Fibrillation','The presence of atrial fibrillation, which is a rapid and irregular beating of the heart\'s upper chambers.','static/plots/3c504208-37a7-4626-86a4-1d68ca198428_plot.png','2025-03-19'),
(57,11,'static/uploads/617a352f-1a56-44b3-b336-53f275e3dab3_F6.png','Fibrillation','The presence of atrial fibrillation, which is a rapid and irregular beating of the heart\'s upper chambers.','static/plots/ce2943c0-99ad-40e4-abd5-3317fffab692_plot.png','2025-03-19'),
(58,11,'static/uploads/cd34f5dd-1e9a-4fed-8738-c58cc412fb09_F6.png','Fibrillation','The presence of atrial fibrillation, which is a rapid and irregular beating of the heart\'s upper chambers.','static/plots/6111cc56-c92a-4f80-a009-7ab0272e08d4_plot.png','2025-03-19'),
(59,12,'static/uploads/c4c19579-3c29-4460-9353-3bf59e7dc614_about.jpg','Normal','Normal ECG pattern, indicating a healthy heart without any significant abnormalities.','static/plots/9242d87a-a6f2-4db8-9fb7-a72414e171da_plot.png','2025-05-07'),
(60,12,'static/uploads/4d802d5e-e3ce-4425-bf04-f6023fddb061_V84.png','Ventricular','The presence of ventricular arrhythmias, abnormal heart rhythms originating from the lower chambers (ventricles).','static/plots/6a1a281e-a3e2-4053-ae78-fd1eb54fcf98_plot.png','2025-05-07'),
(61,12,'static/uploads/9838671a-a2a4-4e52-a95f-1236e983cdeb_N97.png','Normal','Normal ECG pattern, indicating a healthy heart without any significant abnormalities.','static/plots/2b8bf5e9-43ee-47d2-adda-da1360791fe1_plot.png','2025-05-07'),
(62,12,'static/uploads/41c4705c-15b3-4877-84cd-66617cbd1bf3_N97.png','Normal','Normal ECG pattern, indicating a healthy heart without any significant abnormalities.','static/plots/5898275b-4967-487f-8ea2-412c4ab09051_plot.png','2025-05-07');

/*Table structure for table `products` */

DROP TABLE IF EXISTS `products`;

CREATE TABLE `products` (
  `products_id` int(11) NOT NULL AUTO_INCREMENT,
  `category_id` int(11) DEFAULT NULL,
  `pro_name` varchar(100) DEFAULT NULL,
  `desc` varchar(1000) DEFAULT NULL,
  `amount` varchar(100) DEFAULT NULL,
  `image` varchar(100) DEFAULT NULL,
  `qty` decimal(18,0) DEFAULT NULL,
  `seller_id` int(11) DEFAULT NULL,
  PRIMARY KEY (`products_id`)
) ENGINE=MyISAM AUTO_INCREMENT=6 DEFAULT CHARSET=latin1;

/*Data for the table `products` */

insert  into `products`(`products_id`,`category_id`,`pro_name`,`desc`,`amount`,`image`,`qty`,`seller_id`) values 
(1,1,'himalaya skin','samjhvasdjkdwqdqwyhj','250','static/image/9f82a54f-70df-4bbc-989c-7503b4c88cacQ30.png',7,1),
(3,2,'body wash','ashjvashdmw','500','static/image/716149f4-63f3-441e-8978-f403329c2f91Q68.png',58,1),
(4,1,'skkin wash','saddhebdhg','400','static/image/0622b1ba-81b8-4bce-b20b-32a26c3b1b86N10007.png',44,1),
(5,1,'efgh','dvkjb','200','static/image/d5751c56-3557-4f19-8b2e-5cf05cb65d97N959.png',18,1);

/*Table structure for table `ratings` */

DROP TABLE IF EXISTS `ratings`;

CREATE TABLE `ratings` (
  `rating_id` int(50) NOT NULL AUTO_INCREMENT,
  `user_id` int(50) DEFAULT NULL,
  `doctor_id` int(50) DEFAULT NULL,
  `rate` varchar(50) DEFAULT NULL,
  `review` varchar(500) DEFAULT NULL,
  `date_time` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`rating_id`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=latin1;

/*Data for the table `ratings` */

insert  into `ratings`(`rating_id`,`user_id`,`doctor_id`,`rate`,`review`,`date_time`) values 
(1,2,2,'4','NICE','2023-05-26T13:26'),
(2,2,4,'5','GOOD','2023-05-29T13:31'),
(3,2,5,'3','NICE','2023-05-29T13:39'),
(4,2,6,'5','GREAT','2023-05-29T13:39'),
(5,7,5,'3','jygyjhgmhmftftf','2025-03-04'),
(6,7,9,'3','good doctor','2025-03-04'),
(7,11,9,'3','huyhjhbjb','2025-03-09'),
(8,12,12,'5','dtgtr','2025-05-07');

/*Table structure for table `users` */

DROP TABLE IF EXISTS `users`;

CREATE TABLE `users` (
  `user_id` int(50) NOT NULL AUTO_INCREMENT,
  `login_id` int(50) DEFAULT NULL,
  `first_name` varchar(25) DEFAULT NULL,
  `last_name` varchar(25) DEFAULT NULL,
  `house_name` varchar(50) DEFAULT NULL,
  `place` varchar(25) DEFAULT NULL,
  `phn` varchar(10) DEFAULT NULL,
  `email` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`user_id`)
) ENGINE=MyISAM AUTO_INCREMENT=15 DEFAULT CHARSET=latin1;

/*Data for the table `users` */

insert  into `users`(`user_id`,`login_id`,`first_name`,`last_name`,`house_name`,`place`,`phn`,`email`) values 
(9,32,'anu','mohan','dbcdc','kochi','9529625848','rr@gmail.com'),
(10,33,'djfnwhjef','dfndfa','hbjhg','dfbhfbehf','5454584587','sse@gmail.com'),
(11,36,'annathavally','an','anth hise','kochi','7845154154','annathavally@gmail.com'),
(12,41,'sandheep','krishna','hose anme','kochi','7894561230','Sandheep123@gmail.com'),
(13,45,'sam','james','hemstr','aluva','6789368498','sumithps1234@gmail.com'),
(14,47,'lhjk','kj','kjhj','kjhg','9876666666','dvjfdb@dfvd.dbb');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
