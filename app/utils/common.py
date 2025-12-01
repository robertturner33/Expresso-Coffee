def is_dict_subset(main_dict: dict, subset_dict: dict) -> bool:
    """
    Return True if subset_dict is a subset of main_dict.
    A subset means all keys in subset_dict exist in main_dict
    and have the same values.
    """
    for key, value in subset_dict.items():
        if key not in main_dict or main_dict[key] != value:
            return False
    return True