def is_grounded(matches):

    if not matches:
        return False

    top_score = matches[0].score

    if top_score < 0.50:
        return False

    return True