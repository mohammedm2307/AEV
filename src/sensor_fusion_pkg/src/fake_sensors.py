#!/usr/bin/env python3
import rospy
import struct
from sensor_msgs.msg import PointCloud2, PointField
from vision_msgs.msg import Detection2DArray, Detection2D, ObjectHypothesisWithPose
from std_msgs.msg import Header

def talker():
    rospy.init_node('fake_sensors_simulator')
    
    # هننشر الداتا على نفس الـ Topics اللي النود بتاعتك بتسمع منها
    yolo_pub = rospy.Publisher('/vision/detections', Detection2DArray, queue_size=10)
    cloud_pub = rospy.Publisher('/stereo/points', PointCloud2, queue_size=10)
    rate = rospy.Rate(1) # هنبعت رسالة كل ثانية

    rospy.loginfo("Fake Sensors Started! Publishing fake Car at 5.0 meters...")

    while not rospy.is_shutdown():
        header = Header()
        header.stamp = rospy.Time.now()
        header.frame_id = "camera_link"

        # 1. تكوين رسالة يولو وهمية (عربية في نص الصورة)
        yolo_msg = Detection2DArray()
        yolo_msg.header = header
        det = Detection2D()
        det.bbox.center.x = 320.0
        det.bbox.center.y = 240.0
        det.bbox.size_x = 100.0
        det.bbox.size_y = 100.0
        hyp = ObjectHypothesisWithPose()
        hyp.id = 2 # رقم 2 في الكود بتاعك معناه 'car'
        det.results.append(hyp)
        yolo_msg.detections.append(det)

        # 2. تكوين رسالة PointCloud وهمية (أبعادها 320x240 زي ما الكاميرا بتعمل)
        cloud_msg = PointCloud2()
        cloud_msg.header = header
        cloud_msg.height = 240
        cloud_msg.width = 320
        cloud_msg.is_dense = False
        cloud_msg.is_bigendian = False
        cloud_msg.fields = [
            PointField('x', 0, PointField.FLOAT32, 1),
            PointField('y', 4, PointField.FLOAT32, 1),
            PointField('z', 8, PointField.FLOAT32, 1),
        ]
        cloud_msg.point_step = 12
        cloud_msg.row_step = cloud_msg.point_step * cloud_msg.width
        
        # هنملى كل النقط بمسافة 5.0 متر
        buffer = bytearray()
        for y in range(240):
            for x in range(320):
                buffer += struct.pack('<fff', float(x), float(y), 5.0)
        
        cloud_msg.data = buffer

        # إرسال الرسايل في نفس اللحظة عشان الـ Synchronizer بتاعك يلقطهم
        yolo_pub.publish(yolo_msg)
        cloud_pub.publish(cloud_msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
