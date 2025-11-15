import cv2
from ultralytics import YOLO
import numpy as np
import requests
import serial
import time

# Configurações Arduino
arduino_port = 'COM3'  #Trocar para COM4 no notebook de apresentação
baud_rate = 9600
ser = serial.Serial(arduino_port, baud_rate, timeout=1)

#pegar imagem da camera
url = 'http://192.168.15.174/capture' #trocar IP quando configurar em nova rede
yolo_model = YOLO('yolov8n.pt')

#tempo de farol vermelho
N_VS = 5

#formula para calcular tempo de verde
def calcular_tempo_verde(N_VP, N_VS, ciclo_total=20, peso_via_principal=1.5, Tmin=5):
    peso_VP = N_VP * peso_via_principal
    peso_VS = N_VS
    if (peso_VP + peso_VS) == 0:
        return Tmin, Tmin
    Tverde_VP = (peso_VP / (peso_VP + peso_VS)) * ciclo_total
    Tverde_VS = ciclo_total - Tverde_VP
    if Tverde_VS < Tmin:
        Tverde_VS = Tmin
        Tverde_VP = ciclo_total - Tmin
    elif Tverde_VP < Tmin:
        Tverde_VP = Tmin
        Tverde_VS = ciclo_total - Tmin
    return round(Tverde_VP, 2), round(Tverde_VS, 2)

print("Iniciando o loop do semáforo...")

#liga a câmera e processa apenas quando o farol está vermelho
while True:
    try:
        # Liga luz vermelha
        ser.write(f"vermelho-{N_VS}\n".encode())
        print(f"Semáforo vermelho(VS) por {N_VS}s")

        #pega a imagem da câmera em tempo real
        start_time = time.time()
        while time.time() - start_time < N_VS:
            img_resp = requests.get(url, stream=True, timeout=2)
            img_arr = np.array(bytearray(img_resp.content), dtype=np.uint8)
            frame = cv2.imdecode(img_arr, cv2.IMREAD_COLOR)
            if frame is None:
                print("Frame vazio ou erro na captura")
                continue

            #usa YOLO para detectar veiculos
            results = yolo_model(frame)
            result = results[0]
            labels = result.names
            vehicles = ['car', 'truck', 'bus']

            #colocar quadrados para demonstrar veículos identificados
            count_vehicles = 0
            for box in result.boxes:
                cls_id = int(box.cls.cpu().numpy())
                label = labels[cls_id]
                if label in vehicles:
                    count_vehicles += 1
                    xyxy = box.xyxy.cpu().numpy()[0].astype(int)
                    cv2.rectangle(frame, (xyxy[0], xyxy[1]), (xyxy[2], xyxy[3]), (0,255,0), 2)

            #calcula tempo do verde daquele momento
            tempo_verde_vp, tempo_verde_vs = calcular_tempo_verde(count_vehicles, N_VS)

            #mostra na tela quantidade de veiculos
            cv2.putText(frame, f"Veiculos detectados (VP): {count_vehicles}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
            cv2.putText(frame, f"Tempo verde VP: {tempo_verde_vp}s", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
            cv2.putText(frame, f"Tempo verde VS: {tempo_verde_vs}s", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2)

            cv2.imshow("Semaforo YOLOv8", frame)
            if cv2.waitKey(1) == 27:
                ser.close()
                cv2.destroyAllWindows()
                exit(0)

        # passa o tempo calculado para arduino
        ser.write(f"verde-{tempo_verde_vp}\n".encode())
        print(f"Semáforo verde(VP) por {tempo_verde_vp}s")
        start_time = time.time()
        while time.time() - start_time < tempo_verde_vp:
            if cv2.waitKey(1) == 27:
                ser.close()
                cv2.destroyAllWindows()
                exit(0)

        #tempo fixo de amarelo no arduino
        ser.write(f"amarelo-2\n".encode())
        print("Semáforo amarelo por 2s")
        start_time = time.time()
        while time.time() - start_time < 2:
            if cv2.waitKey(1) == 27:
                ser.close()
                cv2.destroyAllWindows()
                exit(0)
    #fechar em caso de erro
    except Exception as e:
        print(f"Erro: {e}")
        ser.close()
        cv2.destroyAllWindows()
        exit(1)