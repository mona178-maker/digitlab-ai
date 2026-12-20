
import numpy as np
from PIL import Image, ImageOps


def preprocess_image(image):

    # 1. Convert to grayscale
    image = image.convert("L")
    pixels = np.array(image, dtype=np.uint8)

    # 2. Reject blank images
    if pixels.std() < 5:
        raise ValueError("No handwriting detected.")

    # 3. Detect background polarity
    borders = np.concatenate([
        pixels[0, :],
        pixels[-1, :],
        pixels[:, 0],
        pixels[:, -1]
    ])

    if np.median(borders) > 127:
        image = ImageOps.invert(image)

    pixels = np.array(image)
    mask = pixels > 30

    if np.count_nonzero(mask) < 15:
        raise ValueError("No handwriting detected.")

    # 4. Reject excessively filled images
    foreground_ratio = np.count_nonzero(mask) / mask.size

    if foreground_ratio > 0.35:
        raise ValueError("Too much of the image is filled.")

    # 5. Find digit boundaries
    rows, cols = np.where(mask)

    x_min, x_max = cols.min(), cols.max() + 1
    y_min, y_max = rows.min(), rows.max() + 1

    image = image.crop((x_min, y_min, x_max, y_max))

    # 6. Resize while preserving aspect ratio
    image.thumbnail((20, 20), Image.Resampling.LANCZOS)

    # 7. Place on 28 x 28 black canvas
    canvas = Image.new("L", (28, 28), 0)

    x = (28 - image.width) // 2
    y = (28 - image.height) // 2

    canvas.paste(image, (x, y))

    # 8. Calculate centre of mass
    array = np.array(canvas, dtype=np.float32)

    total = array.sum()

    if total == 0:
        raise ValueError("No handwriting detected.")

    rows, cols = np.indices(array.shape)

    center_x = (cols * array).sum() / total
    center_y = (rows * array).sum() / total

    # 9. Calculate translation
    shift_x = int(round(13.5 - center_x))
    shift_y = int(round(13.5 - center_y))

    # 10. Shift without wrapping pixels
    shifted = np.zeros_like(array)

    src_x1 = max(0, -shift_x)
    src_x2 = min(28, 28 - shift_x)

    src_y1 = max(0, -shift_y)
    src_y2 = min(28, 28 - shift_y)

    dst_x1 = max(0, shift_x)
    dst_x2 = dst_x1 + (src_x2 - src_x1)

    dst_y1 = max(0, shift_y)
    dst_y2 = dst_y1 + (src_y2 - src_y1)

    shifted[dst_y1:dst_y2, dst_x1:dst_x2] = (
        array[src_y1:src_y2, src_x1:src_x2]
    )

    # 11. Normalize
    shifted = shifted / 255.0

    image_array = shifted.reshape(1, 28, 28, 1)

    processed_image = Image.fromarray(
        (shifted * 255).astype(np.uint8)
    )

    return image_array, processed_image
