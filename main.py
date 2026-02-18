def route(venues: list[int], target: int) -> list[int]:
    shares = {}
    for idx, element in enumerate(venues):
        complemento = target - element
        idx_complemento = shares.get(complemento, None)
        if idx_complemento != None:
            return [idx_complemento, idx]
        shares[element] = idx
    return []