import inspect
from adaption import Adaption

client = Adaption()

targets = {
    "DATASET METHODS": client.datasets,
    "AUTOSCIENTIST METHODS": client.autoscientist,
}

for title, obj in targets.items():
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    for name in dir(obj):
        if name.startswith("_"):
            continue

        method = getattr(obj, name)

        if callable(method):
            try:
                signature = inspect.signature(method)
            except Exception:
                signature = "(signature unavailable)"

            print(f"\n{name}{signature}")

            doc = inspect.getdoc(method)
            if doc:
                print(doc[:1800])

print("\nREAD-ONLY SDK INSPECTION. NO JOB LAUNCHED.")
