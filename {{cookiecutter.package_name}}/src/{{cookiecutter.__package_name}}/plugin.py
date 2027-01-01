"""Register pytask hooks for {{ cookiecutter.package_name }}.

Diagnostics guidelines for plugin developers:

- ``pytask_log_session_header``: return a short plain-text string (or ``None`` to
  omit) as a contribution to the session header. Do not print directly or emit Rich
  markup. Older pytask versions ignore the return value, so never rely on direct
  output and do not require the contribution for functionality.
- Logging: use Python's ``logging`` module (for example, a module-level logger)
  instead of unconditional ``print`` calls for status or verbose command lines.
  This lets pytask's logging options (``--show-capture`` and ``--log-cli``) control
  visibility. Keep messages concise and avoid startup noise.
- Failures: raise exceptions with concise, actionable plain-text context and
  preserve causes with ``raise ... from error``. Do not render or hardcode Rich
  tracebacks or output; let pytask honor ``--tb`` and ``--show-capture``. Avoid
  catching or suppressing failures and printing diagnostics directly.
"""
