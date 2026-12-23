# cli_hygiene.sh
# Lists orgs this machine holds grants for. Run on each developer laptop.
set -euo pipefail
sf org list --all
echo
echo "To remove a grant:  sf org logout --target-org <alias>"
