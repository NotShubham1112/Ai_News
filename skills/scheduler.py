"""
Skill 5: RunDailyScheduler
Sets up daily cron-like automation using scheduler MCP server
"""

from typing import Dict, Any, Optional
import os
import platform

from .base import BaseSkill, SkillResult


class RunDailySchedulerSkill(BaseSkill):
    """
    RunDailyScheduler Skill

    Sets up daily cron-like automation for the full pipeline:
    scrape → generate README → commit → push

    Supports Windows (Task Scheduler), Linux/Mac (cron)
    """

    def __init__(self, console=None):
        super().__init__(console)
        self.skill_name = "RunDailyScheduler"
        self.version = "2.0.0"
        self.system = platform.system().lower()

    def execute(
        self,
        command: str,
        time: str = "09:00",
        task_name: str = "CosmicDailyUpdate",
        **kwargs
    ) -> SkillResult:
        """
        Schedule daily task

        Args:
            command: Command to execute daily
            time: Time to run (HH:MM format)
            task_name: Name for the scheduled task

        Returns:
            SkillResult
        """
        self.log_info(f"Setting up daily scheduler ({time})")

        try:
            if self.system == 'windows':
                return self._setup_windows_task(command, time, task_name)
            else:
                return self._setup_cron_job(command, time, task_name)

        except Exception as e:
            self.log_error(f"Scheduler setup failed: {str(e)}")
            return SkillResult(
                success=False,
                error=str(e)
            )

    def _setup_windows_task(
        self,
        command: str,
        time: str,
        task_name: str
    ) -> SkillResult:
        """Setup Windows Task Scheduler job"""
        try:
            import subprocess

            # Parse time
            hour, minute = time.split(':')

            # Get current working directory
            cwd = os.getcwd()
            python_path = os.path.join(os.environ.get('VIRTUAL_ENV', cwd), 'Scripts', 'python.exe')

            # Create XML task definition
            xml_content = f"""<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>Cosmic CoWork AI Daily Update</Description>
  </RegistrationInfo>
  <Triggers>
    <CalendarTrigger>
      <ScheduleByDay>
        <DaysInterval>1</DaysInterval>
      </ScheduleByDay>
      <StartBoundary>2024-01-01T{time}:00</StartBoundary>
    </CalendarTrigger>
  </Triggers>
  <Actions Context="Author">
    <Exec>
      <Command>{python_path}</Command>
      <Arguments>{command}</Arguments>
      <WorkingDirectory>{cwd}</WorkingDirectory>
    </Exec>
  </Actions>
</Task>
"""

            # Save XML file
            xml_path = os.path.join(os.environ.get('TEMP', '.'), f'{task_name}.xml')
            with open(xml_path, 'w', encoding='utf-16') as f:
                f.write(xml_content)

            # Create task using schtasks
            cmd = f'schtasks /create /tn "{task_name}" /xml "{xml_path}" /f'
            result = subprocess.run(
                cmd,
                shell=True,
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                self.log_success(f"Windows task scheduled: {task_name}")
                self.log(f"   Runs daily at: {time}", "bright_cyan")
                return SkillResult(
                    success=True,
                    data={
                        'task_name': task_name,
                        'schedule': f'daily at {time}',
                        'platform': 'windows'
                    },
                    message=f"Task scheduled daily at {time}"
                )
            else:
                return SkillResult(
                    success=False,
                    error=result.stderr
                )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )

    def _setup_cron_job(
        self,
        command: str,
        time: str,
        task_name: str
    ) -> SkillResult:
        """Setup Linux/Mac cron job"""
        try:
            import subprocess

            # Parse time
            hour, minute = time.split(':')

            # Get absolute path
            cwd = os.getcwd()
            full_command = f"cd {cwd} && {command}"

            # Create cron expression (daily at specified time)
            cron_expr = f"{minute} {hour} * * * {full_command}"

            # Add comment marker for identification
            cron_line = f"# {task_name}\n{cron_expr} # {task_name}\n"

            # Get existing crontab
            result = subprocess.run(
                'crontab -l',
                shell=True,
                capture_output=True,
                text=True
            )

            existing_crontab = result.stdout if result.returncode == 0 else ""

            # Remove existing entry for this task
            lines = existing_crontab.split('\n')
            filtered_lines = []
            skip_next = False

            for line in lines:
                if f"# {task_name}" in line:
                    skip_next = True
                    continue
                if skip_next:
                    skip_next = False
                    continue
                filtered_lines.append(line)

            # Add new entry
            new_crontab = '\n'.join(filtered_lines) + '\n' + cron_line

            # Install new crontab
            result = subprocess.run(
                'echo "$CRONTAB" | crontab -',
                shell=True,
                capture_output=True,
                text=True,
                env={**os.environ, 'CRONTAB': new_crontab}
            )

            if result.returncode == 0:
                self.log_success(f"Cron job scheduled: {task_name}")
                self.log(f"   Runs daily at: {time}", "bright_cyan")
                return SkillResult(
                    success=True,
                    data={
                        'task_name': task_name,
                        'schedule': f'daily at {time}',
                        'cron_expression': cron_expr,
                        'platform': 'unix'
                    },
                    message=f"Cron job scheduled daily at {time}"
                )
            else:
                return SkillResult(
                    success=False,
                    error=result.stderr
                )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )

    def remove_scheduled_task(self, task_name: str = "CosmicDailyUpdate") -> SkillResult:
        """Remove scheduled task"""
        try:
            if self.system == 'windows':
                import subprocess
                result = subprocess.run(
                    f'schtasks /delete /tn "{task_name}" /f',
                    shell=True,
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:
                    return SkillResult(
                        success=True,
                        message=f"Task {task_name} removed"
                    )
                else:
                    return SkillResult(
                        success=False,
                        error=result.stderr
                    )
            else:
                # Remove cron job
                import subprocess
                result = subprocess.run(
                    'crontab -l',
                    shell=True,
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:
                    lines = result.stdout.split('\n')
                    filtered_lines = [l for l in lines if f"# {task_name}" not in l]
                    new_crontab = '\n'.join(filtered_lines)

                    subprocess.run(
                        f'echo "{new_crontab}" | crontab -',
                        shell=True,
                        capture_output=True
                    )

                    return SkillResult(
                        success=True,
                        message=f"Cron job {task_name} removed"
                    )

                return SkillResult(
                    success=False,
                    error="No crontab found"
                )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )

    def list_scheduled_tasks(self) -> SkillResult:
        """List all scheduled tasks"""
        try:
            if self.system == 'windows':
                import subprocess
                result = subprocess.run(
                    'schtasks /query /fo list',
                    shell=True,
                    capture_output=True,
                    text=True
                )

                # Filter for Cosmic tasks
                cosmic_tasks = [
                    line for line in result.stdout.split('\n')
                    if 'cosmic' in line.lower() or 'CosmicDailyUpdate' in line
                ]

                return SkillResult(
                    success=True,
                    data={'tasks': cosmic_tasks},
                    message=f"Found {len(cosmic_tasks)} Cosmic tasks"
                )
            else:
                import subprocess
                result = subprocess.run(
                    'crontab -l',
                    shell=True,
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:
                    # Filter for Cosmic tasks
                    cosmic_jobs = [
                        line for line in result.stdout.split('\n')
                        if 'Cosmic' in line
                    ]

                    return SkillResult(
                        success=True,
                        data={'tasks': cosmic_jobs},
                        message=f"Found {len(cosmic_jobs)} Cosmic cron jobs"
                    )
                else:
                    return SkillResult(
                        success=False,
                        error="No crontab found"
                    )

        except Exception as e:
            return SkillResult(
                success=False,
                error=str(e)
            )
