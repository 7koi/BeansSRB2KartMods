#!/usr/bin/env python3

import os
import subprocess

def dict_to_flags(flags_dict):
    result = []
    for flag, value in flags_dict.items():
        result += [str(flag), str(value)]
    return result

binary = '/home/srb2kart/Kart-Public-1.6/bin/Linux64/Release/lsdl2srb2kart'
flags = {
    '-config': 'kartconfig.cfg',
    '-dedicated': '',
    '-server': '',
    '-password': 'sonicheroes',
}

#load_early = [
#    'KRBL_Barkpark-v3.9.pk3', # provides MAPCQ: MMBN battlefield
#    'KRL_MattiozPack_v1.3.8B.pk3', # provides MAPCQ: Turquoise Hill Zone
#    'KR_RetroRacersPack_V5.4.pk3',# provides MAPCQ: Four Leaf Cleaver (an essential map)
#]
load_early = []
with open('load_early.txt', 'rt') as load_early_file:
    for line in load_early_file:
        stripped_line = line.strip()
        if stripped_line:
            load_early.append(stripped_line)
mods_dir = 'Beans'
mods = os.listdir(mods_dir)
for mod in load_early:
    mods.remove(mod)

mod_paths = []
for mod in load_early + sorted(mods):
    mod_paths.append(os.path.join(mods_dir, mod))

options = {
    '+hm_restat': 1,
    '+horn_unleashhell': 1,
    '+juicebox': 0,
    '+ac_acrohell': 0,
    '+frontrun_enabled': 0,
    '+parry_jawz': 0,
    '+kartspeed': 2,
    '+antigrief': 0,
    '+kmp_bumpspark': 1,
    '+kmp_hardsneakers': 1,
    '+kmp_extendflashtics': 1,
    '+kmp_slowspinout': 1,
    '+kmp_floatingitemfuse': 1,
    '+kmp_itemlimiter': 1,
    '+kmp_orbitlimit': 1,
    '+kmp_hyudoro': 1,
    '+kmp_orbinautfuse': 1,
    '+kmp_growthbump': 1,
    '+kmp_haste': 1,
    '+kmp_respawnpoints': 1,
    '+kmp_shrinkcleanse': 1,
    '+kmp_shrinkduration': 1,
    '+kmp_battleaccel': 1,
    '+karteliminatelast': 'off',
    '+showprogressbar': 'off',
}

command = [binary] + dict_to_flags(flags) + ['-file'] + mod_paths + dict_to_flags(options)
subprocess.run(command)
