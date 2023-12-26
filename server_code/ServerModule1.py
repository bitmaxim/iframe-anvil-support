import anvil.users
import anvil.tables as tables
from anvil.tables import app_tables
import anvil.server

@anvil.server.callable
def get_pages():
  return app_tables.pages.search()
