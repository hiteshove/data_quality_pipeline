import os
import csv
from utils.file_loader import load_files, detect_file_type
from preprocessing import image_preprocess, document_preprocess, audio_preprocess, video_preprocess
from filters import image_filters, audio_filters, video_filters
from classification import classify_documents, classify_images, classify_audio, classify_video
from utils.logger import log


def process_file(file_path, asset_id):
    file_type = detect_file_type(file_path)
    log(f"Processing {file_path} as {file_type}")

    result = {
        "asset_id": f"{asset_id:03}",
        "filename": os.path.basename(file_path),
        "type": file_type,
        "quality": 0.0,
        "status": "rejected",
        "reason": "",
        "metadata": ""
    }

    try:
        if file_type == "image":
            img = image_preprocess.apply_corrections(file_path)
            qscore, reason, metadata = image_filters.quality_score(img)
            result.update({"quality": round(qscore, 2), "reason": reason, "metadata": metadata})
            result["status"] = "accepted" if qscore >= 0.6 else "rejected"
            if result["status"] == "accepted":
                result["reason"] = classify_images.classify(img)

        elif file_type == "document":
            docs = document_preprocess.clean(file_path)
            result.update({"quality": 0.9, "status": "accepted"})
            result["reason"] = "; ".join([classify_documents.classify(doc) for doc in docs])
            result["metadata"] = f"pages={len(docs)}"

        elif file_type == "audio":
            audio = audio_preprocess.clean(file_path)
            qscore, reason, metadata = audio_filters.quality_score(audio, file_path)
            result.update({"quality": round(qscore, 2), "reason": reason, "metadata": metadata})
            result["status"] = "accepted" if qscore >= 0.6 else "rejected"
            if result["status"] == "accepted":
                result["reason"] = classify_audio.classify(audio)

        elif file_type == "video":
            video = video_preprocess.clean(file_path)
            qscore, reason, metadata = video_filters.quality_score(video, file_path)
            result.update({"quality": round(qscore, 2), "reason": reason, "metadata": metadata})
            result["status"] = "accepted" if qscore >= 0.6 else "rejected"
            if result["status"] == "accepted":
                result["reason"] = classify_video.classify(video)

        else:
            result["reason"] = "unknown file type"

    except Exception as e:
        result["status"] = "error"
        result["reason"] = str(e)

    return result


def main(input_dir, output_csv="results.csv"):
    files = load_files(input_dir)
    results = []

    for idx, f in enumerate(files, start=1):
        results.append(process_file(f, idx))

    with open(output_csv, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["asset_id","filename","type","quality","status","reason","metadata"])
        writer.writeheader()
        writer.writerows(results)

    log(f"Results saved to {output_csv}")
    return results


if __name__ == "__main__":
    output = main(r"C:\Users\optimal\Desktop\data_quality_pipeline\data_quality_pipeline\data\input_files")
    print(output)
