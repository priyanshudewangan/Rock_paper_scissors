import cv2

def draw_text_with_bg(img, text, pos, font, scale, color, thickness, bg_color=(0, 0, 0)):
    """Draws text with a background rectangle for better visibility."""
    (w, h), _ = cv2.getTextSize(text, font, scale, thickness)
    x, y = pos
    cv2.rectangle(img, (x, y - h - 5), (x + w, y + 5), bg_color, -1)
    cv2.putText(img, text, (x, y), font, scale, color, thickness)
