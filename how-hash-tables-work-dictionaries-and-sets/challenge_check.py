"""Answer check for the challenge (not shown in the article).
An 8-slot table with the simplest probing rule: if a slot is taken, try the next one."""
EMPTY, DELETED = object(), object()

def slot_order(key, size=8):
    start = hash(key) % size
    return [(start + i) % size for i in range(size)]

def find(slots, key):
    for i in slot_order(key):
        if slots[i] is EMPTY:
            return None                 # an empty slot means "it was never here"
        if slots[i] is not DELETED and slots[i] == key:
            return i
    return None

def put(slots, key):
    found = find(slots, key)            # already stored further along? keep that slot
    if found is not None:
        return found
    for i in slot_order(key):
        if slots[i] is EMPTY or slots[i] is DELETED:
            slots[i] = key
            return i

slots = [EMPTY] * 8
print("214 ->", put(slots, 214), " 422 ->", put(slots, 422), " 302 ->", put(slots, 302))

naive = list(slots); naive[find(naive, 422)] = EMPTY
print("delete 422 by emptying its slot, then find 302:", find(naive, 302))

marked = list(slots); marked[find(marked, 422)] = DELETED
print("delete 422 with a 'deleted' marker, then find 302:", find(marked, 302))
print("a new key can reuse the marked slot: 118 ->", put(marked, 118), "| find 302:", find(marked, 302))
