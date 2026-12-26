import math

C1 = 0x2a5c41d2a1616d597c92d1a391dd47e91d7a41d3258a8acfc45d649b777843bf
N1 = 0xBCBF36BF17ACC8B48C03252F5152AC31BF20545F2DB84EB08C812E2831F259D5
C2 = 0x5098cdd28bc47382e62f95c4b8d9f83e79df72da145aab1a044644fdc154591e
N2 = 0xD51F06E3CEE8765744223509E87172336B51FCB4B3E05093F18C21329D99AA99
C3 = 0xaa2cce7c71a1e697ea13d1afa61ce70a7e011d3b9412fa845a61af4c1e961aa6
N3 = 0xD9326BDA7150E596972BEB8053E44ED1A704ABC6D536D7478218B9D828B99075

ciphers = [C1, C2, C3]
mods = [N1, N2, N3]

def find_N ( mods: list[int]) -> int:
    total = 1
    for m in mods:
        total *= m 
    return total

def find_list_N ( mods: list[int], N: int) -> list[int]:
    Ns = []
    for m in mods:
        x = N // m
        Ns.append(x)
    return Ns

def EEA(x1: int, x2: int) -> int:
    old_r, r = x1 % x2, x2
    old_s, s = 1, 0

    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s

    if old_r != 1:
        raise ValueError(f"Doesnt exist: gcd({x1}, {x2}) = {old_r}")

    return old_s % x2

def list_EEA (mods: list[int], N: list[int]) -> list[int]:
    return  [EEA(n_part, mod) for mod, n_part in zip(mods, N)]


def KTO (cypher: list[int], mods: list[int]) -> int:
    BigN = find_N(mods)
    Nlist = find_list_N(mods, BigN)
    reverseN = list_EEA(mods, Nlist)
    
    res = 0
    for x, y, z in zip(cypher, Nlist, reverseN):
        res = (res + x*y*z) % BigN
    return res

    







