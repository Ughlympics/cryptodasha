import math
import time

#easy rsa with small exponent e=3
# C1 = 0x2a5c41d2a1616d597c92d1a391dd47e91d7a41d3258a8acfc45d649b777843bf
# N1 = 0xBCBF36BF17ACC8B48C03252F5152AC31BF20545F2DB84EB08C812E2831F259D5
# C2 = 0x5098cdd28bc47382e62f95c4b8d9f83e79df72da145aab1a044644fdc154591e
# N2 = 0xD51F06E3CEE8765744223509E87172336B51FCB4B3E05093F18C21329D99AA99
# C3 = 0xaa2cce7c71a1e697ea13d1afa61ce70a7e011d3b9412fa845a61af4c1e961aa6
# N3 = 0xD9326BDA7150E596972BEB8053E44ED1A704ABC6D536D7478218B9D828B99075

#hard rsa with small exponent e=5
C1 = 0x395e52a536912beb6964bca9b30fec8d4d98ec65aeac935131405c961ece5b9d00ce50ea26ba697854dbaa9cd46cf8134cbe706a405f5e56f00207fb209792bf5945948971b080d2dd7438123c42ac74cdd33623e784fc66a3ff6a67b6c3e680a38f91eeebd109436b84412ce967689f0d5f697bfc20bea5da77ed5632231506
N1 = 0xCC4B801799A5458F8D66DAD95281FF122A6AAC02E9D7830B65853C77A74D5B9381F7BC2F302D8A4CB9C4EEE2052360810B82A49B3BECE0F7C7F3E41179EEC6A66F7E0322F6AD1207ABDCA9015D048005D3BE296A0AA010BEC868372B1714FB45BF6F5BAA444B47FFA681E4F4407288A4B138D61B5B420F518693420C1F0B9B0D
C2 = 0x0739d2e6df2a26bbf01c52e6c254d5eb9c3fb6d05fa329b1b0712a4bdcdf9b8b11d154ee1a825f951327d9d24ab71f223259d6a5e2cbe4887e0934c9b6443a24192a30c841d6c557ed28cc6ad343eab4c7fa997069ba1636c24f15b801ae876a0d62722db0fa20fb111cd435faa3f0ea78d793ef2e68cce8d84c0310ac049546
N2 = 0xB1888F629D2AB29BD847C3B81FDF215238EC592A9F9200F6F12A23536242C6B8B9B4C338A8E88DCEFAB9FBA078A27E64ACB94C013F0C8E3DAD1F5E62126A011B573920574A1D367F89D42B17AE0D1DCED53C62B0A5A9689A82371797DCDB1BF44C6D0A203368A7AC5E5DEE5EA0316ACE735AFCE24628F93D42F6EE32F7F26565
C3 = 0x3bd52f93a7e8a43e070b6d09f4f2367798ed6140bd6d3e3885250658acb705570b6a4d07cf2d947494872256735e08f8a126d9f8a9a05800f322e4cba903a6d91c31b86ec84df0d76f00a16b3440ca470de6729328a2d03bee0823af4f072a516737c9a126447d580d1fdde01e57788c3f451000861a698db158f10a0a02145c
N3 = 0xBD430F9E12CCDEAAB4FE8C04BB668971F1EB45DE825A29485A825E34771D6CB63FC5C0010986BD4FC929FC2301F33678EF458664C3121F8E33C3832FF17A9EE0985BA9B0F76D92C1655130237EA4E1AE54A06590F95544E940FBA1BF2B5BEFB3F1F092B27BDD14E88ACD75EAE76D18134C3B959CDC9A51F1DC5B309FBD67911F
C4 = 0x8bed05b0b3e00893f9258c0a6956f94ddfb9665c932a94cce8edee3ff912abc0c328e216b4bc1cbd2549e03dacb49f9dbe76cdf950cfe784755e58c7988873ed6bf380f7246c96f6172d6a3506577db25f951d5c164aa8c2e9daf9c0443a22893cc69695b0405ed78b8fa97129295be4c2ebf5d8740d8273f796ea263ca840ed
N4 = 0xE1606D0FC2AE26C9D22E397C8F23EC29D4D859CCBFCA43CCF485A0CEE03AAF465976791805ECB3DB47ABB9125A4A69FEE22E981839B4369750FD1238A8EB92D43655C8A18291B98017053B152A068BF0B0C26FE4B8ACFA4B7FA306DE50666B2B71D1291ACA92024D9E8D172A30DD2B7FD5BCE57F08FD2B0E6F25099CAE0A6825
C5 = 0x2256694e94b5340fa139bb3f1943c381d36ff75b0edcd48555521c8dc7367135246c63deed67d05b5770e2227b64ddf67dc34029787d6acc60428ebde5a472906ffafe0624b452b8f13eac0ee3bf0dea530ef838d56c0421fe3cc844852822c59607340c4227fabebea6b15be89df10c8c03c24c34dd541b00d35a1087bc3241
N5 = 0x9E4BDF8EB66ADDBCABEAC1EB4B138BAC068B9E0FFF81316EC28A53F793B601C47D0DE6166F1908B2DEC74629C39BA9D6CEB3AB2151C664545B2C5CAF5A34EBBADC6BAA4C873E4281DEF9067E8276EF97832C6A884383F8BE925D9502030DEC8570470EA2638B5ADF19880F1ECF264B81831A8F4D54F1D2FC8B1E829E46C45E75

ciphers = [C1, C2, C3, C4, C5]
mods = [N1, N2, N3, N4, N5]
E = 5

########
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

###########
def KTO (cypher: list[int], mods: list[int]) -> tuple[int, int]:
    BigN = find_N(mods)
    Nlist = find_list_N(mods, BigN)
    reverseN = list_EEA(mods, Nlist)
    
    res = 0
    for x, y, z in zip(cypher, Nlist, reverseN):
        res = (res + x*y*z) % BigN
    return res, BigN

def iroot_newton(C: int, e: int) -> tuple[int, bool]:
    if e < 1:
        raise ValueError("e має бути >= 1")
    if C < 0:
        raise ValueError("C має бути невід'ємним")
    if C in (0, 1) or e == 1:
        return C, True

    x = 1 << ((C.bit_length() + e - 1) // e)
    while True:
        x_next = ((e - 1) * x + C // pow(x, e - 1)) // e
        if x_next >= x:
            break
        x = x_next

    while (x + 1) ** e <= C:
        x += 1
    while x ** e > C:
        x -= 1

    
    #print(f"Знайдене повідомлення m: {x:#x}")
    return x, (x ** e == C)

def attack(ciphers: list[int], mods: list[int], e: int) -> None:
    if len(ciphers) != len(mods) or len(mods) < e:
        raise ValueError("Потрібно щонайменше e пар (cipher, mod)")


    t0 = time.perf_counter()
    C_crt, BigN = KTO(ciphers, mods)
    m, exact = iroot_newton(C_crt, e)

    #print(f"BigN bits: {BigN.bit_length()}")
    elapsed = time.perf_counter() - t0
    print(f"Знайдене повідомлення m: {m:#x}")
    print(f"Час атаки: {elapsed * 1000:.3f} мс")

   # matches = all(pow(m, e, n_i) == c_i for c_i, n_i in zip(ciphers, mods))
    #print(f"Matches all (C_i == m^e mod N_i): {matches}")


if __name__ == "__main__":
    attack(ciphers, mods, E)





    







