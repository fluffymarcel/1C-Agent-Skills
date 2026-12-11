# Установка отдельных Skills

Репозиторий не требует установки Python-пакетов, MCP-сервера или платформы 1С для использования самих Skills. Это папки с инструкциями Markdown. Устанавливайте только те навыки, которые нужны текущему проекту.

## Codex

Запустите PowerShell из корня проекта. Пример устанавливает Skill для BSL:

```powershell
$repo = Join-Path $HOME "1C-Agent-Skills"
if (-not (Test-Path (Join-Path $repo ".git"))) { git clone --depth 1 https://github.com/fluffymarcel/1C-Agent-Skills.git $repo } else { git -C $repo pull --ff-only }
$skill = "1c-bsl-development"
$destination = ".agents\skills"
New-Item -ItemType Directory -Force $destination | Out-Null
Copy-Item (Join-Path $repo "skills\$skill") $destination -Recurse -Force
```

После копирования структура будет такой:

```text
.agents/
  skills/
    1c-bsl-development/
      SKILL.md
```

## Claude Code

Команды те же, измените только папку назначения:

```powershell
$destination = ".claude\skills"
New-Item -ItemType Directory -Force $destination | Out-Null
Copy-Item (Join-Path $repo "skills\$skill") $destination -Recurse -Force
```

## Linux и macOS

Из корня проекта:

```bash
repo="$HOME/1C-Agent-Skills"
if [ ! -d "$repo/.git" ]; then git clone --depth 1 https://github.com/fluffymarcel/1C-Agent-Skills.git "$repo"; else git -C "$repo" pull --ff-only; fi
skill="1c-bsl-development"
mkdir -p ".agents/skills"
cp -R "$repo/skills/$skill" ".agents/skills/"
```

Для Claude Code замени `.agents/skills` на `.claude/skills`.

## Выбрать другой навык

Замени значение `$skill` / `skill` на имя папки из каталога [skills/](../skills/) - например, `1c-query-engineering` или `1c-security-access`. Копируй всю папку навыка, а не только `SKILL.md`: так сохранятся его локальные `references/` и `assets/`, если они появятся.

После установки открой проект в Codex или Claude Code. Навык будет доступен в контексте проекта; если агент не обнаруживает его сразу, перезапусти сессию. Не добавляй каталог в глобальную конфигурацию, если не хочешь включать этот набор Skills во всех проектах.

## Обновление

Повтори `git pull --ff-only` в локальном клоне и скопируй обновлённую папку навыка поверх проектной. Перед заменой пользовательских изменений проверь diff. Репозиторий не выполняет автоматическое обновление уже скопированных Skills.