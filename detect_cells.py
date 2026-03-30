import cv2

def extract_cells(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray, (5,5), 0)

    _, thresh = cv2.threshold(blur, 100, 255, cv2.THRESH_BINARY_INV)

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    cells = []

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)

        if 50 < w < 200 and 50 < h < 200:
            cell = gray[y:y+h, x:x+w]
            cells.append(cell)

    return cells