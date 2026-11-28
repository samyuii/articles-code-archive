def photos_to_upload(photo_ids):
    """Each photo ID once, in the order first seen.

    >>> photos_to_upload(["IMG_0001", "IMG_0002", "IMG_0001"])
    ['IMG_0001', 'IMG_0002']
    """
    uploaded = []
    for photo_id in photo_ids:
        if photo_id not in uploaded:
            uploaded.append(photo_id)
    return uploaded


def photos_to_upload_fast(photo_ids):
    """Same result, but the 'already seen?' check uses a set.

    >>> photos_to_upload_fast(["IMG_0001", "IMG_0002", "IMG_0001"])
    ['IMG_0001', 'IMG_0002']
    """
    seen = set()
    uploaded = []
    for photo_id in photo_ids:
        if photo_id not in seen:
            seen.add(photo_id)
            uploaded.append(photo_id)
    return uploaded
