import cv2
import winsound
from ultralytics import YOLO

# Load trained model
model = YOLO(r"C:\Users\HRITI\runs\detect\train10\weights\best.pt")

cap = cv2.VideoCapture(0)

detected_list = []   # Store detected products

print("Press Q to stop system")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.6)
    annotated_frame = results[0].plot()

    signal_text = "NO OBJECT"

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            class_name = model.names[cls_id]

            detected_list.append(class_name)

            # ✅ If correct bottle (change name if needed)
            if class_name == "bottle":  
                signal_text = "GREEN SIGNAL - CORRECT PRODUCT"
                winsound.Beep(1000, 200)   # Green beep
            else:
                signal_text = "RED SIGNAL - WRONG PRODUCT"
                winsound.Beep(400, 400)    # Red beep

    # Show signal text on screen
    cv2.putText(annotated_frame, signal_text,
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0) if "GREEN" in signal_text else (0, 0, 255),
                3)

    cv2.imshow("Smart Factory Detection", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Print summary after stopping
print("\n---- DETECTION SUMMARY ----")
unique_items = set(detected_list)
correct_count = 0
incorrect_count = 0
for item in unique_items:
    print(f"{item} detected {detected_list.count(item)} times")

print("System Stopped Successfully")    
from openpyxl import Workbook
from openpyxl.chart import PieChart, Reference
if class_name == "bottle":
    signal_text = "GREEN SIGNAL - CORRECT PRODUCT"
    correct_count += 1
    winsound.Beep(1000, 200)
else:
    signal_text = "RED SIGNAL - WRONG PRODUCT"
    incorrect_count += 1
    winsound.Beep(400, 400)

# Create Excel file
wb = Workbook()
ws = wb.active
ws.title = "Factory Dashboard"

# Write data
ws.append(["Status", "Count"])
ws.append(["Correct", correct_count])
ws.append(["Incorrect", incorrect_count])

# Create Pie Chart
chart = PieChart()
labels = Reference(ws, min_col=1, min_row=2, max_row=3)
data = Reference(ws, min_col=2, min_row=1, max_row=3)

chart.add_data(data, titles_from_data=True)
chart.set_categories(labels)
chart.title = "Production Quality Report"

ws.add_chart(chart, "E5")

# Save file
wb.save("Factory_Dashboard.xlsx")

print("Dashboard Created Successfully ✅")