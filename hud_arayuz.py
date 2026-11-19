import cv2
from sympy.codegen.ast import none


def hud_ciz(frame,target_x,target_y,hedef_kutu=None,
            kilitlendi=False,etiket=None,tahmin_noktasi=None):
    height,width = frame.shape[:2]

    center_x = width//2
    center_y = height//2

    cv2.drawMarker(frame,(center_x,center_y),(0,255,0),cv2.MARKER_CROSS,20,1)

    if tahmin_noktasi is not none and hedef_kutu is not None:
        x,y,w,h = hedef_kutu
        tx_onleme, ty_onleme = map(int,tahmin_noktasi)

        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),1)
        cv2.circle(frame,(x+(w//2),y+(h//2)),5,(0,255,255),-1)
        cv2.circle(frame, (x + (w // 2), y + (h // 2)), 6, (0, 0, 0), 1)
        cv2.line(frame,(x+(w//2),y+(h//2)),(tx_onleme,ty_onleme),(255,255,0),1)
        cv2.circle(frame,(tx_onleme,ty_onleme),6,(255,255,0),1)
        if etiket is not None:
            cv2.putText(frame,etiket,(x,max(20,y-10)),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,255,0),2)



    tx,ty =int(target_x),int(target_y)
    if kilitlendi:
        renk = (0,0,255)
        kalinlik = 3
    else:
        renk = (255,0,0)
        kalinlik = 2

    cv2.drawMarker(frame,(tx,ty),renk,cv2.MARKER_TILTED_CROSS,45,kalinlik)
    cv2.circle(frame,(tx,ty),2,(255,255,255),-1)

    if kilitlendi:
        cv2.putText(frame,"STATUS: LOCKED",(20,45),
                    cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,0,255),2)

    elif hedef_kutu is not None:
        cv2.putText(frame, "STATUS: TRACKING", (20, 45),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    else:
        cv2.putText(frame, "STATUS: SCANNING", (20, 45),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 200, 0), 2)
