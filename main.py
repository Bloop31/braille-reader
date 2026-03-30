import cv2
import torch
from preprocess import preprocess_image
from detect_cells import extract_cells
from model.model import BrailleCNN
import torchvision.transforms as transforms
from tts import speak
import time
last_spoken_time = 0
model = BrailleCNN()
model.load_state_dict(torch.load("model/braille_cnn.pth"))
model.eval()

labels = "abcdefghijklmnopqrstuvwxyz"

transform = transforms.Compose([
    transforms.ToPILImage(),
    transforms.Resize((28,28)),
    transforms.Grayscale(),
    transforms.ToTensor()
])

cap = cv2.VideoCapture(0)
is_speaking = False
while True:
    ret, frame = cap.read()

    thresh = preprocess_image(frame)
    cells = extract_cells(frame)

    text = ""
    if len(cells) == 0:
        continue
    for cell in cells[:5]:
        
        img = transform(cell).unsqueeze(0)

        output = model(img)
        pred = torch.argmax(output, 1)

        text += labels[pred]

    print(f"Detected: '{text}' | Cells: {len(cells)}")

    cv2.imshow("Frame", frame)
    cv2.imshow("Processed", thresh)

    key = cv2.waitKey(30)

    if key == ord('r'):
        if text.strip() != "":
            speak(text)
            time.sleep(1)   # allow engine to reset

    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()