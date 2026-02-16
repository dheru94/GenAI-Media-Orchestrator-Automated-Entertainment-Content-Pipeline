from app.services.script_service import ScriptService

script_service = ScriptService()

script = script_service.generate_script("Aries today")

print("\nGenerated Script:\n")
print(script)