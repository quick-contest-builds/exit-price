"""Exit Price rules: what an owner may cut from a deposit, agreed before it is paid."""
def allowed(item, months, asked=None, bill=False):
    k = item["kind"]
    if k == "never": return 0
    if k == "upto":            # shrinks to nothing over the agreed life, if there is one
        cap = item["cap"]
        if item.get("life"): cap = round(cap * max(0, 1 - months / item["life"]))
        return cap if asked is None else min(asked, cap)
    if k == "bill":            # needs a bill
        if asked is None: return item["cap"]
        return min(asked, item["cap"]) if bill else 0
    if k == "damage":          # real damage: outside the promise, needs a bill and a photo
        return 0 if asked is None or not bill else asked
    raise ValueError(k)

A = [dict(n="Painting", kind="upto", cap=12000, life=36), dict(n="Deep cleaning", kind="upto", cap=3000),
     dict(n="AC service", kind="bill", cap=1500), dict(n="Lift and moving", kind="never"),
     dict(n="Broken fittings", kind="damage")]
B = [dict(n="Painting", kind="upto", cap=24500), dict(n="Deep cleaning", kind="upto", cap=3000)]
worst = lambda items, m: sum(allowed(i, m) for i in items)

if __name__ == "__main__":
    D = 100000
    for m in (6, 11, 24, 36): print(m, worst(A, m), D - worst(A, m))
    a, b = worst(A, 11), worst(B, 11)
    print("A true month", 25000 + a/11, "B", 24500 + b/11)
    asks = [("Painting", 25000), ("Deep cleaning", 3000), ("Lift and moving", 2000), ("Broken fittings", 8500)]
    ok = [allowed(next(i for i in A if i["n"] == n), 11, x) for n, x in asks]
    print("asked", sum(x for _, x in asks), "back", D - sum(x for _, x in asks), "agreed", ok, D - sum(ok))
