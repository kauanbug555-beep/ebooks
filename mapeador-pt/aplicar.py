# Aplica a traducao pt_BR no QtScrcpy v4.2.1 (Apache-2.0)
# Uso: python aplicar.py <pasta-do-QtScrcpy>
import pathlib, shutil, sys
raiz = pathlib.Path(sys.argv[1]); aqui = pathlib.Path(__file__).parent
shutil.copy(aqui/'pt_BR.ts', raiz/'QtScrcpy/res/i18n/pt_BR.ts')
def troca(caminho, velho, novo):
    p=raiz/caminho; t=p.read_text(encoding='utf-8-sig')
    assert velho in t, f'nao achei em {caminho}: {velho[:60]}'
    p.write_text(t.replace(velho,novo),encoding='utf-8')
troca('QtScrcpy/res/i18n/CMakeLists.txt','ko_KR.ts','ko_KR.ts\n    ${CMAKE_CURRENT_SOURCE_DIR}/pt_BR.ts')
troca('QtScrcpy/res/res.qrc','<file>i18n/ko_KR.qm</file>','<file>i18n/ko_KR.qm</file>\n        <file>i18n/pt_BR.qm</file>')
troca('QtScrcpy/main.cpp','''    } else if (Config::getInstance().getLanguage() == "ko_KR") {
        language = QLocale::Korean;
    }''','''    } else if (Config::getInstance().getLanguage() == "ko_KR") {
        language = QLocale::Korean;
    } else if (Config::getInstance().getLanguage() == "pt_BR") {
        language = QLocale::Portuguese;
    }''')
troca('QtScrcpy/main.cpp','''    case QLocale::Korean:
        languagePath += "ko_KR.qm";
        break;''','''    case QLocale::Korean:
        languagePath += "ko_KR.qm";
        break;
    case QLocale::Portuguese:
        languagePath += "pt_BR.qm";
        break;''')
troca('QtScrcpy/ui/dialog.cpp','m_configLanguageBox->addItem("한국어", "ko_KR");',
      'm_configLanguageBox->addItem("한국어", "ko_KR");\n    m_configLanguageBox->addItem("Português (Brasil)", "pt_BR");')
troca('config/config.ini','Language=Auto','Language=pt_BR')
troca('.gitmodules','git@github.com:barry-ran/QtScrcpyCore.git','https://github.com/barry-ran/QtScrcpyCore.git')
print('traducao aplicada')
