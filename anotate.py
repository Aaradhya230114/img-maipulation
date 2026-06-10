import cv2
import matplotlib.pyplot as plt

image_path="example (1).jpg"
image=cv2.imread(image_path)

image_rgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

h,w,_=image_rgb.shape

r1_w,r1_h=150,150
top_left1=(20,20)
bottom_right1=(top_left1[0]+r1_w,top_left1[1]+r1_h)
cv2.rectangle(image_rgb,top_left1,bottom_right1,(0,255,255),5)

r2_w,r2_h=200,150
top_left2=(w-r2_w-20,h-r2_h-20)
bottom_right2=(top_left2[0]+r2_w,top_left2[1]+r2_h)
cv2.rectangle(image_rgb,top_left2,bottom_right2,(255,0,255),-1)

c1_x=top_left1[0]+r1_w//2
c1_y=top_left1[1]+r1_h//2
c2_x=top_left2[0]+r2_w//2
c2_y=top_left2[1]+r2_h//2
cv2.circle(image_rgb,(c1_x,c1_y),15,(0,255,0),-1)
cv2.circle(image_rgb,(c2_x,c2_y),30,(0,255,0),-1)

cv2.line(image_rgb,(c1_x,c1_y),(c2_x,c2_y),(0,255,0),8)

cv2.putText(image_rgb,"who's the little kid?",(c1_x-40,c1_y+40),cv2.FONT_HERSHEY_SCRIPT_SIMPLEX,1,(255,0,0),2,cv2.LINE_AA)
cv2.putText(image_rgb,"It's Thomas",(c2_x-40,c2_y+40),cv2.FONT_HERSHEY_SCRIPT_SIMPLEX,1,(255,0,0),2,cv2.LINE_AA)

start=(w-50,20)
end=(w-50,h-20)

cv2.arrowedLine(image_rgb,start,end,(255,255,0),5,tipLength=0.09)
cv2.arrowedLine(image_rgb,end,start,(0,0,255),5,tipLength=0.09)
plt.figure(figsize=(12,8))
plt.imshow(image_rgb)
plt.title("annotated image")
plt.show()