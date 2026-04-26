#!/bin/bash
set -e
CRON_SCRIPT="/home/ubuntu/.openclaw/workspace/scripts/update_report_cron.sh"
PY_SCRIPT="/home/ubuntu/.openclaw/workspace/update_report.py"
CRON_JOB="*/5 * * * * bash ${CRON_SCRIPT}" # Run every 5 minutes

# Ensure the python script exists and is executable
if [ ! -f "$PY_SCRIPT" ]; then
  echo "Error: ${PY_SCRIPT} not found."
  exit 1
fi
chmod +x "$PY_SCRIPT"

# Create the shell wrapper script for cron
echo "#!/bin/bash" > "$CRON_SCRIPT"
echo "set -e" >> "$CRON_SCRIPT"
echo "cd /home/ubuntu/.openclaw/workspace" >> "$CRON_SCRIPT"
echo "python3 $PY_SCRIPT" >> "$CRON_SCRIPT"
chmod +x "$CRON_SCRIPT"

# Add to crontab
# Check if already exists to avoid duplicates
if ! crontab -l 2>/dev/null | grep -Fq "$CRON_JOB"; then
  (crontab -l 2>/dev/null; echo "$CRON_JOB") | crontab -
  echo "Cron job added: ${CRON_JOB}"
else
  echo "Cron job already exists."
fi

echo "Setup complete for automated report updates."
