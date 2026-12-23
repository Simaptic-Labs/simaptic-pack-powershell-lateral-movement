from simaptic.server.core.db.base import SessionLocal
from simaptic.server.core.exceptions import ModuleValidationException
from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.option_util import coerce_legacy_value


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        params = dict(context.params)
        script_end = "\nInvoke-SSHCommand "

        # if a credential ID is specified, try to parse
        cred_id = params["CredID"]
        if cred_id != "":
            with SessionLocal() as db:
                cred = context.main_menu.credentialsv2.get_by_id(db, cred_id)

                if not cred:
                    raise ModuleValidationException("CredID is invalid!")

                if cred.username != "":
                    params["Username"] = str(cred.username)
                if cred.password != "":
                    params["Password"] = str(cred.password)

        if params["Username"] == "":
            raise ModuleValidationException(
                "[!] Either 'CredId' or Username/Password must be specified."
            )
        if params["Password"] == "":
            raise ModuleValidationException(
                "[!] Either 'CredId' or Username/Password must be specified."
            )

        for option, raw_value in params.items():
            values = coerce_legacy_value(raw_value)
            if (
                option.lower() != "agent"
                and option.lower() != "credid"
                and values
                and values != ""
            ):
                if values.lower() == "true":
                    # if we're just adding a switch
                    script_end += " -" + str(option)
                else:
                    script_end += " -" + str(option) + " " + str(values)

        return context.finish(script_end)
