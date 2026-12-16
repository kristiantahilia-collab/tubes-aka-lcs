def load_snap_dataset(filepath):
    """
    Membaca file facebook_combined.txt (Edge List)
    dan mengubahnya menjadi Adjacency List.
    """
    adj = {}  

    with open(filepath, "r") as file:
        for baris in file:
            bagian = baris.strip().split()
            if len(bagian) != 2:
                continue 

            u = int(bagian[0]) 
            v = int(bagian[1]) 

            if u not in adj:
                adj[u] = []

            if v not in adj:
                adj[v] = []
                
            adj[u].append(v)
            adj[v].append(u)

    return adj

def siapkan_data_uji(adj, n, mode="normal"):
    """Menyiapkan dua list urutan aktivitas (A dan B) dengan panjang n."""
    akun_terurut = sorted(adj.keys())


    wadah_a = []  
    wadah_b = []   

    for i in range(len(akun_terurut)):
        akun_id = akun_terurut[i]
        if i % 2 == 0:
            wadah_a.extend(adj[akun_id])
        else:
            wadah_b.extend(adj[akun_id])

    if mode == "best":
        A = wadah_a[:n]
        B = list(A)
        return A, B

    elif mode == "worst":
        A = wadah_a[:n]
        set_A = set(A)

        B = []
        kandidat = 0
        while len(B) < n:
            if kandidat not in set_A:
                B.append(kandidat)
            kandidat += 1
        return A, B

    else:  # mode == "normal" 
        A = wadah_a[:n]
        B = wadah_b[:n]
        return A, B