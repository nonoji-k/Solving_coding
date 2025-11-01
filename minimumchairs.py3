class Order:
    def _init_(self, arr, dur, Vip):
        self.arr = arr
        self.dur = dur
        self.Vip = Vip

def solve():
    n = int(input().strip())
    orders = []
    for _ in range(n):
        a, d, v = map(int, input().split())
        orders.append(Order(a, d, v))
    orders.sort(key=lambda x: (x.arr, -x.Vip, x.dur))
    curr_t = 0
    wait = []
    ch_need = 0
    on_g = None
    i = 0
    finished = 0
    while finished < n:
        while i < n and orders[i].arr <= curr_t:
            wait.append(orders[i])
            i += 1
            wait.sort(key=lambda x: (-x.Vip, x.arr, x.dur))
            ch_need = max(ch_need, len(wait))

        if on_g is None:
            if wait:
                next_od = wait.pop(0)
                on_g = curr_t + next_od.dur
                ch_need = max(ch_need, len(wait))
            else:
                if i < n:
                    curr_t = orders[i].arr
                continue
        else:
            next_eve = on_g
            if i < n:
                next_eve = min(on_g, orders[i].arr)
            while i < n and orders[i].arr <= next_eve:
                wait.append(orders[i])
                i += 1
                wait.sort(key=lambda x: (-x.Vip, x.arr, x.dur))
                ch_need = max(ch_need, len(wait))
            curr_t = next_eve
            if curr_t == on_g:
                on_g = None
                finished += 1

    print(ch_need, end='')

if _name_ == "_main_":
    solve()