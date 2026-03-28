import os

TRANSLATIONS = {
    "en": {
        "inherits": "Inherits",
        "not_newable": "Not newable",
        "not_newable_desc": "This object cannot be created by scripts using `Instance.New()`.",
        "abstract": "Abstract Object",
        "abstract_desc": "This object exists only to serve as a foundation for other objects. It cannot be accessed directly, but its properties are documented below.\n\n    Additionally, it cannot be created in the creator menu or with `Instance.New()`.",
        "service": "Service Object",
        "service_desc": "This object is automatically created by Polytoria. Additionally, scripts cannot change its parent.",
        "static_class": "Static Class",
        "static_class_desc": "This object is a static class. It can be accessed by using its name as a keyword like this: `%s`.\n\n    Additionally, it cannot be created in the creator menu or with `Instance.New()`.",
        "server_exclusive": "This is only available to the server. It can only be accessed within server scripts.",
        "client_exclusive": "This is only available to the client. It can only be accessed within local scripts.",
        "nosync": "Does not sync!",
        "nosync_desc": "This object does not sync across the server and client. It is recommended to avoid changing its properties from %ss, as the changes will not be visible to players.",
        "readonly": "This property is read-only and cannot be modified.",
        "comingsoon": "This currently does not exist but has been promised by Polytoria developers.",
        "ambiguous": "Not to be confused with %s, %s",
        "ambiguous_multi": "Not to be confused with:",
        "parameters": "Parameters",
        "optional_param": "this parameter is optional"
    },
    "es": {
        "inherits": "Hereda de",
        "not_newable": "No instanciable",
        "not_newable_desc": "Este objeto no puede ser creado por scripts usando `Instance.New()`.",
        "abstract": "Objeto Abstracto",
        "abstract_desc": "Este objeto existe solo para servir como fundación de otros objetos. No puede ser accedido directamente, pero sus propiedades se documentan abajo.\n\n    Adicionalmente, no se puede instanciar con `Instance.New()`.",
        "service": "Objeto de Servicio",
        "service_desc": "Este objeto es creado automáticamente por Polytoria. Adicionalmente, los scripts no pueden cambiar su padre (parent).",
        "static_class": "Clase Estática",
        "static_class_desc": "Este objeto es una clase estática. Puede accederse usando su nombre como palabra clave así: `%s`.\n\n    Adicionalmente, no puede crearse en el menú de creador ni con `Instance.New()`.",
        "server_exclusive": "Esto solo está disponible para el servidor. Solo puede accederse mediante server scripts.",
        "client_exclusive": "Esto solo está disponible para el cliente. Solo puede accederse mediante local scripts.",
        "nosync": "¡No se sincroniza!",
        "nosync_desc": "Este objeto no se sincroniza entre servidor y cliente. Se recomienda evitar cambiar sus propiedades desde los %ss, ya que los cambios no serán visibles para los jugadores.",
        "readonly": "Esta propiedad es de solo lectura (read-only) y no puede ser modificada.",
        "comingsoon": "Esto actualmente no existe pero fue prometido por los desarrolladores de Polytoria.",
        "ambiguous": "No confundir con %s, %s",
        "ambiguous_multi": "No confundir con:",
        "parameters": "Parámetros",
        "optional_param": "este parámetro es opcional"
    }
}

def t(lang, key):
    return TRANSLATIONS.get(lang.lower(), TRANSLATIONS["en"]).get(key, TRANSLATIONS["en"][key])


def getClassLink(className):
    # Find the actual link for the input classname by searching for the markdown file
    search_path = "docs/objects/"
    for root, dirs, files in os.walk(search_path):
        for file in files:
            if file.endswith(".md"):
                if file[:-3] == className:
                    filePath = os.path.join(root, file)
                    filePath = filePath[len(search_path):]
                    filePath = filePath[:-3]
                    if "enums/" in filePath:
                        return "[:polytoria-%s: %s](/objects/%s)" % ("Enum", className, filePath)
                    return "[:polytoria-%s: %s](/objects/%s)" % (className, className, filePath)
    return "?"

def getDirectory(category):
    # Find the actual link for the input classname by searching for the markdown file
    search_path = "docs/objects/" + category
    linkPath = "/objects/"
    if category == "removed":
        search_path = "docs/removed"
        linkPath = "/"

    results = []
    for root, dirs, files in os.walk(search_path):
        for file in files:
            className = file[:-3]
            if file.endswith(".md") and className != "index":
                filePath = os.path.join(root, file)
                filePath = filePath[len(search_path):]
                filePath = filePath[:-3]
                if category == "enums":
                    results.append("[:polytoria-%s: %s](%s)" % ("Enum", className, (linkPath + category + "/" + className)))
                else:
                    results.append("[:polytoria-%s: %s](%s)" % (className, className, (linkPath + category + "/" + className)))
    results.sort()
    return results

"Define macros"
def define_env(env):


    """
    Used to generate the "Inherited from" links in the documentation.
    This runs custom logic to find the correct link for a given class name,
    as the class name is not always equivalent to the markdown file's path.

    This assumes that the class is correctly placed in the docs/objects/ folder.
    """
    @env.macro
    def inherits(className):
        lang = env.conf['theme']['language']
        return "%s %s\n{ data-search-exclude }" % (t(lang, 'inherits'), getClassLink(className))

    @env.macro
    def directory(category):
        return '\n'.join(["- " + item for item in getDirectory(category)])

    @env.macro
    def directorySort(categories):
        text = ""
        for i in range(len(categories)):
            categoryText = ""
            category = getDirectory(categories[i])
            categoryName = categories[i]
            categoryName = categoryName[0].upper() + categoryName[1:]
            if categoryName == "Ui": categoryName = "UI"
            if categoryName == "Static-classes": categoryName = "Static Classes"

            for v in range(len(category)):
                categoryText += "- " + category[v] + "\n"
            categoryText = "## " + categoryName + "\n" + categoryText + "\n---"
            text += "\n" + categoryText
        return text

    @env.macro
    def ambiguous(className, description):
        lang = env.conf['theme']['language']
        return "!!! note \"%s\"" % (t(lang, 'ambiguous') % (getClassLink(className), description))

    # Classes is an array of pairs of class names and descriptions
    @env.macro
    def ambiguousMultiple(classes):
        lang = env.conf['theme']['language']
        text = f"!!! note \"{t(lang, 'ambiguous_multi')}\""
        for i in range(len(classes)):
            text += "\n    - %s (%s)\n" % (getClassLink(classes[i][0]), classes[i][1])
        return text





    @env.macro
    def notnewable():
        lang = env.conf['theme']['language']
        return f"""<div data-search-exclude markdown>

!!! warning \"{t(lang, 'not_newable')}\"
    {t(lang, 'not_newable_desc')}

    </div>"""

    @env.macro
    def abstract():
        lang = env.conf['theme']['language']
        return f"""<div data-search-exclude markdown>
!!! danger \"{t(lang, 'abstract')}\"
    {t(lang, 'abstract_desc')}
</div>"""

    @env.macro
    def service():
        lang = env.conf['theme']['language']
        return f"""<div data-search-exclude markdown>
!!! example \"{t(lang, 'service')}\"
    {t(lang, 'service_desc')}
</div>"""

    @env.macro
    def staticclass(className):
        lang = env.conf['theme']['language']
        return f"""<div data-search-exclude markdown>
!!! tip \"{t(lang, 'static_class')}\"
    {t(lang, 'static_class_desc') % (className)}
</div>"""

    @env.macro
    def serverexclusive():
        lang = env.conf['theme']['language']
        return f"!!! warning \"{t(lang, 'server_exclusive')}\""

    @env.macro
    def clientexclusive():
        lang = env.conf['theme']['language']
        return f"!!! warning \"{t(lang, 'client_exclusive')}\""

    @env.macro
    def nosync():
        lang = env.conf['theme']['language']
        return f"""<div data-search-exclude markdown>
!!! failure \"{t(lang, 'nosync')}\"
    {t(lang, 'nosync_desc') % (getClassLink('Script'))}
</div>"""

    @env.macro
    def readonly():
        lang = env.conf['theme']['language']
        return f"!!! warning \"{t(lang, 'readonly')}\""

    @env.macro
    def comingsoon():
        lang = env.conf['theme']['language']
        return f"!!! failure \"{t(lang, 'comingsoon')}\""

    @env.macro
    def classLink(className):
        return getClassLink(className)


    """
    !!! NOT SAFE FOR PRODUCTION USE !!!
    """
    @env.macro
    def doc_env():
        "Document the environment"
        return {name:getattr(env, name) for name in dir(env) if not name.startswith('_')}

# define list of friendly names for method and property types
type_friendlyname_table = {
    "bool": "boolean",
    "array": "[]"
}

parametertype_friendlyname_table = {
    "bool": "boolean"
}

def property(name, lang):
    value = name[3:] # in form "name:type=value"
    name = value.split(":")[0].strip()
    property_type = value.split(":")[1].strip()
    if property_type in type_friendlyname_table:
        property_type = type_friendlyname_table[property_type]

    default_value = ""
    type_text = property_type
    has_link = False
    if (getClassLink(property_type) != "?"):
        property_type = getClassLink(property_type)
        has_link = True
    else:
        property_type = "%s" % (property_type)

    split = value.split("=")
    split[0] = split[0].replace(name+':', '').strip()
    if split[0] in type_friendlyname_table:
        split[0] = type_friendlyname_table[split[0]]
    if getClassLink(split[0]) != "?":
        split[0] = getClassLink(split[0])
        has_link = True
    if not has_link:
        split[0] = "`%s`" % (split[0])
    if len(split) > 1:
        property_type = split[0]
        default_value = split[1]
        type_text = "%s = `%s`" % (property_type, default_value)
    else:
        type_text = "%s" % (split[0])



    return "### :polytoria-Property: %s : %s { #%s data-toc-label=\"%s\" }" % (name, type_text, name, name)

def event(name, lang):
    value = name[3:]
    name = value.split(":")[0].strip().split("(")[0].strip()

    parametersList = ""

    parameters = ''.join(value.split("("))
    parameters = parameters.split(")")[0].replace(name, '').split(',')
    if "(" in value:
        for i in range(len(parameters)):
            v = parameters[i].replace(':', '').strip()

            sections = v.split(';')
            if len(sections) == 1:
                sections.insert(0, "")
            param_name = sections[0].strip()
            param_type = sections[1].strip()

            parts = param_type.split('=')
            if len(parts) > 0:
                for part in range(len(parts)):
                    if parts[part] in parametertype_friendlyname_table:
                        parts[part] = parametertype_friendlyname_table[parts[part]]

                    if getClassLink(parts[part]) != "?":
                        parts[part] = getClassLink(parts[part])
                    else:
                        parts[part] = "`" + parts[part] + "`"
            param_type = ' = '.join(parts)

            optional_msg = ""
            if "?" in param_name:
                optional_msg = f" - {t(lang, 'optional_param')}"
                param_name = param_name.replace('?','')

            if param_name != "":
                v = "%s [ %s ]%s" % (param_name, param_type, optional_msg)
            else:
                v = param_type

            parameters[i] = v

        if len(parameters) > 1:
            parametersList = f"\n??? quote \"{t(lang, 'parameters')}\"\n" + "\n\n".join(["    " + item for item in parameters])
        elif len(parameters) == 1:
            parametersList = f"\n!!! quote \"**{t(lang, 'parameters')}:** <span style=\"font-weight: normal;\">" + parameters[0] + "</span>\""

    return "### <a href=\"/objects/types/Event/\">:polytoria-Event:</a> %s { #%s data-toc-label=\"%s\" }%s" % (name, name, name, parametersList)

def method(name, lang):
    value = name[3:] # in form "name:type"
    name = value.split(":")[0].strip().split("(")[0].strip()

    property_type = ""
    has_link = False
    if 1 < len(value.split(":")):
        property_type = value.split(":")[1].strip()
        if property_type in type_friendlyname_table:
            property_type = type_friendlyname_table[property_type]
        if getClassLink(property_type) != "?":
            property_type = getClassLink(property_type)
            has_link = True

    if property_type != "":
        if has_link == False:
            property_type = "`" + property_type + "`"
        property_type = "→ " + property_type

    parametersList = ""

    parameters = ''.join(value.split("("))
    parameters = parameters.split(")")[0].replace(name, '').split(',')
    if "(" in value:
        for i in range(len(parameters)):
            v = parameters[i].replace(':', '').strip()

            sections = v.split(';')
            if len(sections) == 1:
                sections.insert(0, "")
            param_name = sections[0].strip()
            param_type = sections[1].strip()

            parts = param_type.split('=')
            if len(parts) > 0:
                for part in range(len(parts)):
                    if parts[part] in parametertype_friendlyname_table:
                        parts[part] = parametertype_friendlyname_table[parts[part]]

                    if getClassLink(parts[part]) != "?":
                        parts[part] = getClassLink(parts[part])
                    else:
                        parts[part] = "`" + parts[part] + "`"
            param_type = ' = '.join(parts)

            optional_msg = ""
            if "?" in param_name:
                optional_msg = f" - {t(lang, 'optional_param')}"
                param_name = param_name.replace('?','')

            if param_name != "":
                v = "%s [ %s ]%s" % (param_name, param_type, optional_msg)
            else:
                v = param_type

            parameters[i] = v

        if len(parameters) > 1:
            parametersList = f"\n??? quote \"{t(lang, 'parameters')}\"\n" + "\n\n".join(['    ' + item for item in parameters])
        elif len(parameters) == 1:
            parametersList = f"\n!!! quote \"**{t(lang, 'parameters')}:** <span style=\"font-weight: normal;\">" + parameters[0] + "</span>\""

    return "### :polytoria-Method: %s %s { #%s data-toc-label=\"%s\" }%s" % (name, property_type, name, name, parametersList)

def on_pre_page_macros(env):
    #find headers with { macroName } at the end and replace with the associated macro
    markdown_text = env.markdown
    try:
        lang = env.conf['theme']['language']
    except Exception:
        lang = 'en'
    lines = markdown_text.split("\n")
    for i in range(len(lines)):
        if lines[i].endswith("{ property }"):
            lines[i] = property(lines[i][:-len("{ property }")], lang)
        elif lines[i].endswith("{ event }"):
            lines[i] = event(lines[i][:-len("{ event }")], lang)
        elif lines[i].endswith("{ method }"):
            lines[i] = method(lines[i][:-len("{ method }")], lang)
    markdown_text = "\n".join(lines)
    env.markdown = markdown_text
