"""Module for generating the Sauvage at Home competition entry recipe file."""

import os
from pathlib import Path

MAX_CHARS = 1000

ENTRY_TEXT = """Sauvage DIY 10ml EdP (20%):
Notes: Top Bergamot, Heart Sichuan Pepper/Lavender/Star Anise, Base Ambroxan/Vanilla.
Materials:
- Ambroxan: 0.4g (Base)
- Vanilla absolute: 0.1g (Base)
- Sichuan Pepper EO: 5 drops (Heart)
- Lavender EO: 8 drops (Heart)
- Star Anise EO: 3 drops (Heart)
- Calabrian Bergamot EO: 15 drops (Top)
- Perfumers Alcohol 95%: 7.2ml
- Distilled Water: 1.4ml

Mixing Order:
1. Dissolve Ambroxan and vanilla in alcohol.
2. Blend in Sichuan pepper, lavender, star anise, and bergamot.
3. Slowly add water and stir well.
Maceration: Seal and age 2 weeks in a cool dark place, swirling daily.
Dilution: 10ml total at 20% concentration.
Safety: Ventilate room. Keep from open flames. Conduct 24h skin patch test before wear. Store in amber glass away from light."""


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, f"Recipe length {len(ENTRY_TEXT)} exceeds {MAX_CHARS} chars"
    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / 'entry.txt'
    entry_path.write_text(ENTRY_TEXT, encoding='utf-8')
    entry_path.chmod(0o644)
    print(len(ENTRY_TEXT))


if __name__ == '__main__':
    main()

# Formula balance: Heavy ambroxan and bergamot load mirrors the high-diffusion, clean-woody profile of modern masculine fougeres, supported by spicy pepper and sweet herbal/vanillic warmth.
