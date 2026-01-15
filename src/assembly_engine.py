import os
import jinja2
import logging
from src.config import TEMPLATES_DIR

class AssemblyEngine:
    def __init__(self):
        self.env = jinja2.Environment(
            loader=jinja2.FileSystemLoader(TEMPLATES_DIR),
            autoescape=jinja2.select_autoescape(['html', 'xml'])
        )

    def get_templates(self):
        try:
            return [f for f in os.listdir(TEMPLATES_DIR) if f.endswith('.j2')]
        except FileNotFoundError:
            return []

    def assemble(self, context_data, template_name='default.j2'):
        try:
            template = self.env.get_template(template_name)
            return template.render(**context_data)
        except jinja2.TemplateNotFound:
            logging.error(f"Template {template_name} not found.")
            return "Error: Template not found."
        except Exception as e:
            logging.error(f"Error rendering template: {e}")
            return f"Error rendering template: {e}"
