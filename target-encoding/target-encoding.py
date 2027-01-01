def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    dict = {}
    for i in range(len(categories)):
        prev_sum = 0 
        prev_count = 0
        if categories[i] in dict:
            prev_sum, prev_count = dict[categories[i]]
        dict[categories[i]] = (prev_sum + targets[i], + prev_count + 1)
    #print(dict)
    ret = []
    for category in categories:
        sum, count = dict[category]
        ret.append(sum / count)
    return ret