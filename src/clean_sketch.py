import cv2
import numpy as np

def clean_sketch(image_path):
        # IMREAD_GRAYSCALE: WE only care about the brightness of the image, not the color

        photo = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
        print(photo.shape)

        # Remove black bars at the top and bottom
        photo = photo[photo.mean(axis=1) > 40]

        # Make every photo 1000 pixels high
        scale = 1000 / photo.shape[0]
        small = cv2.resize(photo, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)

        # Keep only thin dark lines
        brush = np.ones((15, 15), np.uint8)
        lines = cv2.morphologyEx(small, cv2.MORPH_BLACKHAT, brush)

        cv2.imwrite("data/a_lines.png", lines)

        # Ink or not ink?
        ink = (lines > 30).astype(np.uint8)

        # Thicken the lines so nearby ones join
        big_brush = np.ones((25, 25), np.uint8)
        blobs = cv2.dilate(ink, big_brush)

        cv2.imwrite("data/b_blobs.png", blobs * 255)

        # Find the biggest shape that does not touch the photo's edge
        count, labels, stats, centers = cv2.connectedComponentsWithStats(blobs)
        height, width = small.shape
        biggest = 0

        for i in range(1, count):
            x, y, w, h, area = stats[i]
            rows, cols = np.where((labels == i) & (ink == 1))
            touches_edge = cols.min() == 0 or rows.min() == 0 or cols.max() == width - 1 or rows.max() == height - 1
            if not touches_edge and w * h > biggest:
                biggest = w * h
                box = (x, y, w, h)
                best = i

        if biggest < 20000:
            raise SystemExit("No drawing found. Leave more space around it and try again.")
        x, y, w, h = box
        print("Found the drawing at:", x, y, w, h)

        # Draw a box around it
        cv2.rectangle(small, (x, y), (x + w, y + h), 0, 4)
        cv2.imwrite("data/c_found.png", small)

        # Cut the drawing from the big photo
        left, top = int(x / scale), int(y / scale)
        right, bottom = int((x + w) / scale), int((y + h) / scale)
        drawing = photo[top:bottom, left:right]

        # Remove shadows, so the paper is evenly white
        paper = cv2.GaussianBlur(drawing, (0, 0), 40)
        even = cv2.divide(drawing, paper, scale=255)

        # Dark pixels become black, everything else becomes white
        clean = np.where(even < 200, 0, 255).astype(np.uint8)

        # Keep only the chosen shape and everything inside it
        shape = (labels == best).astype(np.uint8)
        outline, _ = cv2.findContours(shape, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        keep = cv2.drawContours(np.zeros_like(shape), outline, -1, 1, -1)
        keep = cv2.resize(keep[y:y + h, x:x + w], (clean.shape[1], clean.shape[0]), interpolation=cv2.INTER_NEAREST)
        clean[keep == 0] = 255
        cv2.imwrite("data/d_clean.png", clean)
        print("Clean size:", clean.shape)
        return clean



result = clean_sketch("data/hulk.jpg")
