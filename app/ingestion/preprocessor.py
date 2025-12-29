def preprocess(docs):
    processed = []

    for d in docs:
        text = (
            f"Course {d.get('course')} is scheduled on "
            f"{d.get('day')} from {d.get('time')} "
            f"in room {d.get('room')}."
        )

        processed.append({
            "id": str(d["_id"]),
            "text": text,
            "metadata": {
                "course": d.get("course"),
                "day": d.get("day")
            }
        })

    return processed
