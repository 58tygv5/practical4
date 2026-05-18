import os
import time
from PIL import Image
import multiprocessing as mp

FULL_PATH = "C:/Users/Мрак/Desktop/второй семестр/python/practical_4"

def process_image(args):
    input_path, output_path = args
    img = Image.open(input_path)
    img = img.rotate(90, expand=True)
    img = img.resize((800, 600), Image.LANCZOS)
    img = img.convert("L")
    img.save(output_path)
    return output_path

def process_sequential(image_files, output_dir):
    start_time = time.time()
    for input_path in image_files:
        filename = os.path.basename(input_path)
        output_path = os.path.join(output_dir, f"out_{filename}")
        process_image((input_path, output_path))
    end_time = time.time()
    return end_time - start_time

def process_parallel(image_files, output_dir, num_workers=None):
    start_time = time.time()
    if num_workers is None:
        num_workers = mp.cpu_count()
    
    args_list = []
    for input_path in image_files:
        filename = os.path.basename(input_path)
        output_path = os.path.join(output_dir, f"out_{filename}")
        args_list.append((input_path, output_path))
    
    with mp.Pool(processes=num_workers) as pool:
        pool.map(process_image, args_list)
    end_time = time.time()
    return end_time - start_time

def create_test_images():
    from PIL import ImageDraw
    import random
    
    test_images_dir = os.path.join(FULL_PATH, "test_images")
    os.makedirs(test_images_dir, exist_ok=True)
    num_images = 5
    
    for i in range(num_images):
        width = random.randint(400, 1200)
        height = random.randint(400, 900)
        img = Image.new("RGB", (width, height))
        draw = ImageDraw.Draw(img)
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        draw.rectangle([(0, 0), (width, height)], fill=color)
        file_path = os.path.join(test_images_dir, f"img_{i}.jpg")
        img.save(file_path)

def main():
    create_test_images()
    
    image_dir = os.path.join(FULL_PATH, "test_images")
    output_dir = os.path.join(FULL_PATH, "processed")
    os.makedirs(output_dir, exist_ok=True)
    
    image_files = []
    for f in os.listdir(image_dir):
        if f.endswith(".jpg"):
            image_files.append(os.path.join(image_dir, f))
    image_files.sort()
    
    print(f"Найдено изображений: {len(image_files)}")
    
    seq_time = process_sequential(image_files, output_dir)
    print(f"Последовательная обработка: {seq_time:.4f} сек")
    
    for f in os.listdir(output_dir):
        os.remove(os.path.join(output_dir, f))
    
    par_time = process_parallel(image_files, output_dir)
    print(f"Параллельная обработка (multiprocessing.Pool): {par_time:.4f} сек")

if __name__ == "__main__":
    main()