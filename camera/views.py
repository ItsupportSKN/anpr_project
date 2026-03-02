import cv2
from django.shortcuts import render, redirect
from django.http import StreamingHttpResponse
from .models import PlateLog

camera_ip = "rtsp://admin:Frn@20221222@10.1.30.232:554/Streaming/Channels/101"

def gen_frames():
    cap = cv2.VideoCapture(camera_ip)

    while True:
        success, frame = cap.read()
        if not success:
            break
        else:
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()

            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

def video_feed(request):
    return StreamingHttpResponse(
        gen_frames(),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )

def index(request):
    if request.method == "POST":
        plate = request.POST.get("plate_number")
        if plate:
            PlateLog.objects.create(plate_number=plate)
            return redirect("index")

    logs = PlateLog.objects.all().order_by("-timestamp")
    return render(request, "camera/index.html", {"logs": logs})