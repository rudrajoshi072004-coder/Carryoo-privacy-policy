"""Write the public Carryoo pages. Does not deploy."""

from __future__ import annotations

import build_index
import driver_partner_page
import enterprise_page
import support_page


def main() -> None:
    build_index.main()
    enterprise_page.main()
    driver_partner_page.main()
    support_page.main()


if __name__ == "__main__":
    main()
