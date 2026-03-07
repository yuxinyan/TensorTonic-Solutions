import numpy as np

def pad_sequences(seqs, pad_value=0, max_len=None):
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    max_size = max_len
    if max_len is None:
        max_size = max(len(seq) for seq in seqs)
    ret = []
    for i in range(len(seqs)):
        tmp = seqs[i][:max_size]
        tmp += [pad_value for _ in range(max_size - len(seqs[i]))]
        ret.append(tmp)
    return ret