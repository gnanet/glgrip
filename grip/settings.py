"""\
Default Configuration

Do NOT change the values here for risk of accidentally committing them.
Override them using command-line arguments or with a settings_local.py in
this directory or in ~/.grip/settings.py instead.
"""

HOST = 'localhost'
PORT = 6419
DEBUG = False
DEBUG_GRIP = False
CACHE_DIRECTORY = 'cache-{version}'
AUTOREFRESH = True
QUIET = False

# Note: For security concerns, please don't save your GitHub/GitLab password in your
# local settings.py. Use a personal access token instead:
# https://github.com/settings/tokens/new?scopes=
#
# To use a personal access token set PASSWORD = 'glpat-value_of_the_token'
# for GitLab you can leave USERNAME as None

USERNAME = None
PASSWORD = None

# Custom GitHub/Gitlab API
#
# RENDER_BACKEND can be 'github' / 'gitlab'  (default None -> github)
# For private GitLab installations set API_URL to 'https://your-gitlab-hostname'
# To enable special linked resources you can set CONTEXT to the respective 'organisation/repository'

RENDER_BACKEND = None
API_URL = None
CONTEXT = None

# Custom styles
STYLE_URLS = []
