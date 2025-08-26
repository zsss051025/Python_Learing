import cv2

# 读取图像（OpenCV 默认读取为 BGR 格式）
img = cv2.imread('/home/zssss/Photo/trytry.jpg')  # 替换为你的图片路径

# 检查图像是否读取成功
if img is None:
    print("无法读取图像，请检查路径是否正确")
else:
    # 创建窗口显示图像
    cv2.namedWindow('Image', cv2.WINDOW_NORMAL)  # 可调整窗口大小
    cv2.imshow('Image', img)
    
    # 等待按键（0 表示无限等待）
    cv2.waitKey(0)
    
    # 关闭所有窗口
    cv2.destroyAllWindows()