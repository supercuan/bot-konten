import json
import random
from datetime import datetime, timedelta

def get_family_name(game):
    families = [
        "Gates of Olympus",
        "Starlight Princess",
        "Sweet Bonanza",
        "Sugar Rush",
        "Mahjong Wins",
        "Mahjong Ways",
        "Big Bass",
        "5 Lions",
        "The Dog House",
        "Wild West Gold"
    ]

    for family in families:
        if game.startswith(family):
            return family

    return game

def load_games():
    with open("games.json", "r", encoding="utf-8") as file:
        return json.load(file)

def get_theme(games):
    text = " ".join(games)

    if "Sweet Bonanza" in text or "Sugar Rush" in text:
        return random.choice([
            "Candy Fortune Kingdom",
            "Sweet Maxwin Wonderland",
            "Neon Candy Jackpot"
        ])

    if "Gates" in text:
        return random.choice([
            "Olympus Divine Empire",
            "Zeus Thunder Kingdom",
            "Olympus Gold Storm"
        ])

    if "Starlight" in text:
        return random.choice([
            "Celestial Princess Realm",
            "Galaxy Starlight Kingdom",
            "Moonlight Fortune Empire"
        ])

    if "Mahjong" in text:
        return random.choice([
            "Dragon Emperor Palace",
            "Golden Mahjong Kingdom",
            "Ancient Chinese Fortune"
        ])

    return random.choice([
        "Luxury Gold Casino",
        "Diamond High Roller",
        "Vegas Royal Night"
    ])

def pick_games(data, viral_count, non_viral_count):
    viral_pool = data["pragmatic"]["viral"] + data["pg_soft"]["viral"]
    non_viral_pool = data["pragmatic"]["non_viral"] + data["pg_soft"]["non_viral"]

    selected = []
    used_families = set()

    random.shuffle(viral_pool)
    random.shuffle(non_viral_pool)

    for game in viral_pool:
        family = get_family_name(game)

        if family not in used_families:
            selected.append(game)
            used_families.add(family)

        if len(selected) == viral_count:
            break

    non_viral_selected = []

    for game in non_viral_pool:
        family = get_family_name(game)

        if family not in used_families:
            non_viral_selected.append(game)
            used_families.add(family)

        if len(non_viral_selected) == non_viral_count:
            break

    games = selected + non_viral_selected
    random.shuffle(games)

    return games


def make_jam_gacor(start_min_hour, start_max_hour, end_min_hour, end_max_hour):
    start_hour = random.randint(start_min_hour, start_max_hour)
    start_minute = random.randint(0, 59)
    end_hour = random.randint(end_min_hour, end_max_hour)
    end_minute = random.randint(0, 59)
    return f"{start_hour:02d}.{start_minute:02d} - {end_hour:02d}.{end_minute:02d}"


def make_jam_gacor_fixed_end(start_min_hour, start_max_hour, end_hour, end_minute_min, end_minute_max):
    start_hour = random.randint(start_min_hour, start_max_hour)
    start_minute = random.randint(0, 59)
    end_minute = random.randint(end_minute_min, end_minute_max)
    return f"{start_hour:02d}.{start_minute:02d} - {end_hour:02d}.{end_minute:02d}"


def format_games(games):
    medals = ["🥇", "🥈", "🥉", "🏅", "🏅", "🏅"]
    return "\n".join([f"{medals[i]} {game}" for i, game in enumerate(games)])

def make_jam_konten_1():
    start_hour = random.randint(15, 16)
    start_minute = random.randint(0, 59)

    end_hour = 18
    end_minute = random.randint(15, 59)

    return f"{start_hour:02d}.{start_minute:02d} - {end_hour:02d}.{end_minute:02d}"

def make_jam_konten_2():
    start_hour = random.randint(18, 19)
    start_minute = random.randint(30, 59)

    end_hour = 0
    end_minute = random.randint(5, 25)

    return f"{start_hour:02d}.{start_minute:02d} - {end_hour:02d}.{end_minute:02d}"

def make_jam_konten_3():
    start_hour = random.randint(0, 1)
    start_minute = random.randint(0, 59)

    end_hour = 14
    end_minute = random.randint(30, 59)

    return f"{start_hour:02d}.{start_minute:02d} - {end_hour:02d}.{end_minute:02d}"

def generate_content(title, icon, games, jam_gacor, theme):
    return f"""{icon} {title}

⏰ Jam Gacor: {jam_gacor}
🎯 Kode Hoki: {random.randint(100, 999)}

TOP {len(games)} GAME GACOR

{format_games(games)}

👑 Tema Poster:
{theme}
"""


def generate_3_contents():
    data = load_games()

    themes_1 = ["Golden Fortune Empire", "Dragon Treasure Palace", "Royal Afternoon Riches"]
    themes_2 = ["Luxury Gold Casino", "Diamond High Roller", "Vegas Royal Night"]
    themes_3 = ["Galaxy Fortune Kingdom", "Olympus Divine Empire", "Cyber Maxwin Universe"]

    konten_1_games = pick_games(data, 2, 1)
    konten_2_games = pick_games(data, random.choice([3, 4]), 2)
    konten_3_games = pick_games(data, 5, 1)

    premium_games = [
        "Gates of Olympus 1000",
        "Gates of Olympus Super Scatter",
        "Starlight Princess 1000",
        "Sweet Bonanza 2500",
        "Mahjong Ways 2"
    ]

    if not any(game in premium_games for game in konten_3_games):
        konten_3_games[0] = random.choice(premium_games)

    contents = [
        generate_content("KONTEN 1", "🌅", konten_1_games, make_jam_konten_1(), get_theme(konten_1_games)),
        generate_content("KONTEN 2", "🌙", konten_2_games, make_jam_konten_2(), get_theme(konten_2_games)),
        generate_content("KONTEN 3", "🌌", konten_3_games, make_jam_konten_3(), get_theme(konten_3_games)),
    ]

    return "\n━━━━━━━━━━━━━━\n\n".join(contents)


if __name__ == "__main__":
    print(generate_3_contents())