chain_length = {}

for i in range(1, 1000000):
    length = 1
    term = i
    while term > 1:

        if chain_length.get(term) is not None:
            length += chain_length[term]
            length -= 1
            break

        if term % 2 == 0:
            term /= 2
        else:
            term = 3 * term + 1
        length += 1

    chain_length[i] = length

max_length = 1
res = 1

for starting_number in chain_length:
    if chain_length[starting_number] > max_length:
        max_length = chain_length[starting_number]
        res = starting_number