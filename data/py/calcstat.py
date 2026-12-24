# Created by Giseldah

import math
import struct

def CalcStat(SName, SLvl, SParam = None):
    SN = SName.strip().upper()
    L = SLvl
    N = 1; C = ''
    if isinstance(SParam, (int, float)):
        N = SParam
    elif isinstance(SParam, str):
        C = SParam
 
    Result = 0

    if SN > 'MINCOMPOSURERESIST':
        if SN < 'TACMITMPRATPCAPR':
            if SN > 'PHYMITT':
                if SN > 'RUNEKEEPERCDBASEAGILITY':
                    if SN > 'STDPROGHEALTH':
                        if SN < 'TACMAS':
                            if SN < 'STOUTSHADOWEYEVITALITY':
                                if SN < 'STOUTAXERDTRAITDISEASERESISTP':
                                    if SN < 'STOUTAXERDPSVONENAME':
                                        if SN == 'STDPROGRATINGS':
                                            if L <= 0:
                                                Result = 0.0
                                            elif L <= 50:
                                                Result = LinFmod(N,1.0,10.0,1,50,L,1)
                                            elif L <= 60:
                                                Result = LinFmod(CalcStat("StdProgRatings",50,N),1.0,1.5,50,60,L,1)
                                            elif L <= 65:
                                                Result = LinFmod(CalcStat("StdProgRatings",60,N),1.0,1.333,60,65,L,1)
                                            elif L <= 75:
                                                Result = LinFmod(CalcStat("StdProgRatings",65,N),1.0,1.5,65,75,L,1)
                                            elif L <= 85:
                                                Result = LinFmod(CalcStat("StdProgRatings",75,N),1.0,1.5,75,85,L,1)
                                            elif L <= 95:
                                                Result = LinFmod(CalcStat("StdProgRatings",85,N),1.0,1.445,85,95,L,1)
                                            elif L <= 100:
                                                Result = LinFmod(CalcStat("StdProgRatings",95,N),1.0,1.39,95,100,L,1)
                                            elif L <= 105:
                                                Result = LinFmod(CalcStat("StdProgRatings",100,N),1.0,1.33,100,105,L,1)
                                            elif L <= 115:
                                                Result = LinFmod(CalcStat("StdProgRatings",105,N),1.1,1.5,106,115,L,1)
                                            elif L <= 120:
                                                Result = LinFmod(CalcStat("StdProgRatings",115,N),1.15,1.25,116,120,L,1)
                                            elif L <= 130:
                                                Result = LinFmod(CalcStat("StdProgRatings",120,N),1.15,1.5,121,130,L,1)
                                            elif L <= 140:
                                                Result = LinFmod(CalcStat("StdProgRatings",130,N),1.15,2.0,131,140,L,1)
                                            elif L <= 150:
                                                Result = LinFmod(CalcStat("StdProgRatings",140,N),1.3,2.205,141,150,L,1)
                                            elif L <= 160:
                                                Result = LinFmod(CalcStat("StdProgRatings",150,N),1.3,2.0,151,160,L,1)
                                            else:
                                                Result = LinFmod(CalcStat("StdProgRatings",160,N),1.0,2.0,161,170,L,1)
                                        elif SN == 'STDPROGRATINGSOLD':
                                            if 151 <= L <= 160:
                                                Result = LinFmod(CalcStat("StdProgRatings",150,N),1,2.0,151,160,L,1)
                                            else:
                                                Result = CalcStat("StdProgRatings",L,N)
                                    elif SN > 'STOUTAXERDPSVONENAME':
                                        if SN == 'STOUTAXERDPSVONEVITALITY':
                                            Result = CalcStat("StoutUnwritDestVitality",L)
                                        elif SN == 'STOUTAXERDPSVTWONAME':
                                            Result = ""
                                        elif SN == 'STOUTAXERDTRAITAGILITY':
                                            Result = CalcStat("StoutWrBlackLAgility",L)
                                    else:
                                        Result = "Unwritten Destiny"
                                elif SN > 'STOUTAXERDTRAITDISEASERESISTP':
                                    if SN > 'STOUTAXERDTRAITSHADOWMITP':
                                        if SN == 'STOUTAXERDTRAITVITALITY':
                                            Result = CalcStat("StoutShadowEyeVitality",L)
                                        elif SN == 'STOUTAXERDTRAITWILL':
                                            Result = CalcStat("StoutUnyieldingWill",L)
                                        elif SN == 'STOUTDOOMDRASAFATE':
                                            Result = -CalcStat("FateT",L,0.4)
                                    elif SN < 'STOUTAXERDTRAITSHADOWMITP':
                                        if SN == 'STOUTAXERDTRAITFATE':
                                            Result = CalcStat("StoutDoomDrasaFate",L)
                                        elif SN == 'STOUTAXERDTRAITMIGHT':
                                            Result = CalcStat("StoutWrBlackLMight",L)
                                        elif SN == 'STOUTAXERDTRAITPHYMITP':
                                            Result = CalcStat("StoutUnyieldingPhyMitP",L)
                                    else:
                                        Result = CalcStat("StoutWrBlackLShadowMitP",L)
                                else:
                                    Result = CalcStat("StoutWrBlackLDiseaseResistP",L)
                            elif SN > 'STOUTSHADOWEYEVITALITY':
                                if SN < 'TACDMGPBONUS':
                                    if SN > 'STOUTWRBLACKLAGILITY':
                                        if SN == 'STOUTWRBLACKLDISEASERESISTP':
                                            Result = 1.0
                                        elif SN == 'STOUTWRBLACKLMIGHT':
                                            Result = CalcStat("MightT",L,1.0)
                                        elif SN == 'STOUTWRBLACKLSHADOWMITP':
                                            Result = 1.0
                                    elif SN < 'STOUTWRBLACKLAGILITY':
                                        if SN == 'STOUTUNWRITDESTVITALITY':
                                            Result = CalcStat("VitalityT",L,1.0)
                                        elif SN == 'STOUTUNYIELDINGPHYMITP':
                                            Result = 1.0
                                        elif SN == 'STOUTUNYIELDINGWILL':
                                            Result = CalcStat("WillT",L,1.0)
                                    else:
                                        Result = CalcStat("AgilityT",L,1.0)
                                elif SN > 'TACDMGPBONUS':
                                    if SN > 'TACDMGPRATPB':
                                        if SN == 'TACDMGPRATPC':
                                            Result = CalcStat("OutDmgPRatPC",L)
                                        elif SN == 'TACDMGPRATPCAP':
                                            Result = CalcStat("OutDmgPRatPCap",L)
                                        elif SN == 'TACDMGPRATPCAPR':
                                            Result = CalcStat("OutDmgPRatPCapR",L)
                                    elif SN < 'TACDMGPRATPB':
                                        if SN == 'TACDMGPPRAT':
                                            Result = CalcStat("OutDmgPPRat",L,N)
                                        elif SN == 'TACDMGPRATP':
                                            Result = CalcStat("OutDmgPRatP",L,N)
                                        elif SN == 'TACDMGPRATPA':
                                            Result = CalcStat("OutDmgPRatPA",L)
                                    else:
                                        Result = CalcStat("OutDmgPRatPB",L)
                                else:
                                    Result = CalcStat("OutDmgPBonus",L)
                            else:
                                Result = -CalcStat("VitalityT",L,0.4)
                        elif SN > 'TACMAS':
                            if SN > 'TACMITHPRATPCAPR':
                                if SN < 'TACMITLPRATPCAPR':
                                    if SN > 'TACMITLPRATPA':
                                        if SN == 'TACMITLPRATPB':
                                            Result = CalcStat("MitLightPRatPB",L)
                                        elif SN == 'TACMITLPRATPC':
                                            Result = CalcStat("MitLightPRatPC",L)
                                        elif SN == 'TACMITLPRATPCAP':
                                            Result = CalcStat("MitLightPRatPCap",L)
                                    elif SN < 'TACMITLPRATPA':
                                        if SN == 'TACMITLPBONUS':
                                            Result = CalcStat("MitLightPBonus",L)
                                        elif SN == 'TACMITLPPRAT':
                                            Result = CalcStat("MitLightPPRat",L,N)
                                        elif SN == 'TACMITLPRATP':
                                            Result = CalcStat("MitLightPRatP",L,N)
                                    else:
                                        Result = CalcStat("MitLightPRatPA",L)
                                elif SN > 'TACMITLPRATPCAPR':
                                    if SN > 'TACMITMPRATPA':
                                        if SN == 'TACMITMPRATPB':
                                            Result = CalcStat("MitMediumPRatPB",L)
                                        elif SN == 'TACMITMPRATPC':
                                            Result = CalcStat("MitMediumPRatPC",L)
                                        elif SN == 'TACMITMPRATPCAP':
                                            Result = CalcStat("MitMediumPRatPCap",L)
                                    elif SN < 'TACMITMPRATPA':
                                        if SN == 'TACMITMPBONUS':
                                            Result = CalcStat("MitMediumPBonus",L)
                                        elif SN == 'TACMITMPPRAT':
                                            Result = CalcStat("MitMediumPPRat",L,N)
                                        elif SN == 'TACMITMPRATP':
                                            Result = CalcStat("MitMediumPRatP",L,N)
                                    else:
                                        Result = CalcStat("MitMediumPRatPA",L)
                                else:
                                    Result = CalcStat("MitLightPRatPCapR",L)
                            elif SN < 'TACMITHPRATPCAPR':
                                if SN < 'TACMITCILVLFILTER':
                                    if SN > 'TACMAST':
                                        if SN == 'TACMIT':
                                            Result = EquSng(StatLinInter("PntMPTacMit","ItemPntS","MitMediumPRatPB","AdjItemMit",L,N,2))
                                        elif SN == 'TACMITC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("TacMitCI",CalcStat("TacMitCILvlFilter",L,N),N),2)
                                        elif SN == 'TACMITCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPTacMitC","ItemPntS","MitMediumPRatPB","AdjCreepMit",L,N))
                                    elif SN < 'TACMAST':
                                        if SN == 'TACMASC':
                                            Result = CalcStat("MasteryC",L,N)
                                        elif SN == 'TACMASCI':
                                            Result = CalcStat("MasteryCI",L,N)
                                        elif SN == 'TACMASOLD':
                                            Result = CalcStat("Mastery",L,N)
                                    else:
                                        Result = CalcStat("MasteryT",L,N)
                                elif SN > 'TACMITCILVLFILTER':
                                    if SN > 'TACMITHPRATPA':
                                        if SN == 'TACMITHPRATPB':
                                            Result = CalcStat("MitHeavyPRatPB",L)
                                        elif SN == 'TACMITHPRATPC':
                                            Result = CalcStat("MitHeavyPRatPC",L)
                                        elif SN == 'TACMITHPRATPCAP':
                                            Result = CalcStat("MitHeavyPRatPCap",L)
                                    elif SN < 'TACMITHPRATPA':
                                        if SN == 'TACMITHPBONUS':
                                            Result = CalcStat("MitHeavyPBonus",L)
                                        elif SN == 'TACMITHPPRAT':
                                            Result = CalcStat("MitHeavyPPRat",L,N)
                                        elif SN == 'TACMITHPRATP':
                                            Result = CalcStat("MitHeavyPRatP",L,N)
                                    else:
                                        Result = CalcStat("MitHeavyPRatPA",L)
                                else:
                                    Result = TranslateValue((0.0,),(565,),N)
                            else:
                                Result = CalcStat("MitHeavyPRatPCapR",L)
                        else:
                            Result = CalcStat("Mastery",L,N)
                    elif SN < 'STDPROGHEALTH':
                        if SN < 'RUNEKEEPERCDWILLTORESIST':
                            if SN > 'RUNEKEEPERCDFATETONCPR':
                                if SN < 'RUNEKEEPERCDPHYMITTONONPHYMIT':
                                    if SN > 'RUNEKEEPERCDMIGHTTOOUTHEAL':
                                        if SN == 'RUNEKEEPERCDMIGHTTOTACMAS':
                                            Result = 2.0
                                        elif SN == 'RUNEKEEPERCDMIGHTTOTACMIT':
                                            Result = 1.0
                                        elif SN == 'RUNEKEEPERCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                    elif SN < 'RUNEKEEPERCDMIGHTTOOUTHEAL':
                                        if SN == 'RUNEKEEPERCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'RUNEKEEPERCDHASPOWER':
                                            Result = 1
                                        elif SN == 'RUNEKEEPERCDMIGHTTOCRITHIT':
                                            Result = 1.0
                                    else:
                                        Result = 2.0
                                elif SN > 'RUNEKEEPERCDPHYMITTONONPHYMIT':
                                    if SN > 'RUNEKEEPERCDVITALITYTONCMR':
                                        if SN == 'RUNEKEEPERCDWILLTOCRITHIT':
                                            Result = 1.0
                                        elif SN == 'RUNEKEEPERCDWILLTOEVADE':
                                            Result = 2.0
                                        elif SN == 'RUNEKEEPERCDWILLTOPHYMIT':
                                            Result = 1.0
                                    elif SN < 'RUNEKEEPERCDVITALITYTONCMR':
                                        if SN == 'RUNEKEEPERCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'RUNEKEEPERCDVITALITYTOICMR':
                                            Result = 0.012
                                        elif SN == 'RUNEKEEPERCDVITALITYTOMORALE':
                                            Result = 4.5
                                    else:
                                        Result = 0.12
                                else:
                                    Result = 1.0
                            elif SN < 'RUNEKEEPERCDFATETONCPR':
                                if SN < 'RUNEKEEPERCDBASENCPR':
                                    if SN > 'RUNEKEEPERCDBASEICPR':
                                        if SN == 'RUNEKEEPERCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightM",L)
                                        elif SN == 'RUNEKEEPERCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                        elif SN == 'RUNEKEEPERCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRL",L)
                                    elif SN < 'RUNEKEEPERCDBASEICPR':
                                        if SN == 'RUNEKEEPERCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                        elif SN == 'RUNEKEEPERCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRL",L)
                                    else:
                                        Result = CalcStat("ClassBaseICPR",L)
                                elif SN > 'RUNEKEEPERCDBASENCPR':
                                    if SN > 'RUNEKEEPERCDCALCTYPECOMPHYMIT':
                                        if SN == 'RUNEKEEPERCDCALCTYPENONPHYMIT':
                                            Result = 12
                                        elif SN == 'RUNEKEEPERCDCALCTYPETACMIT':
                                            Result = 25
                                        elif SN == 'RUNEKEEPERCDFATETOICPR':
                                            Result = 0.015
                                    elif SN < 'RUNEKEEPERCDCALCTYPECOMPHYMIT':
                                        if SN == 'RUNEKEEPERCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                        elif SN == 'RUNEKEEPERCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                        elif SN == 'RUNEKEEPERCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillH",L)
                                    else:
                                        Result = 12
                                else:
                                    Result = CalcStat("ClassBaseNCPR",L)
                            else:
                                Result = 0.15
                        elif SN > 'RUNEKEEPERCDWILLTORESIST':
                            if SN > 'SORCERESSCDHASPOWER':
                                if SN < 'STDMORALEH':
                                    if SN > 'STALKERCDCALCTYPENONPHYMIT':
                                        if SN == 'STALKERCDCALCTYPETACMIT':
                                            Result = 27
                                        elif SN == 'STALKERCDHASPOWER':
                                            Result = 1
                                        elif SN == 'STATC':
                                            Result = CalcStat(C,L)
                                    elif SN < 'STALKERCDCALCTYPENONPHYMIT':
                                        if SN == 'SPEARPIERCEDMG':
                                            Result = CalcStat("CombatDamageModDamageItem",L,-0.65)
                                        elif SN == 'STALKERCANBLOCK':
                                            Result = 1
                                        elif SN == 'STALKERCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                    else:
                                        Result = 14
                                elif SN > 'STDMORALEH':
                                    if SN > 'STDPOWERH':
                                        if SN == 'STDPOWERL':
                                            Result = EquSng(DecSng(CalcStat("DirectEnergy",L,23583.0/1200.0)))
                                        elif SN == 'STDPROGDAMAGE':
                                            if L <= 0:
                                                Result = 0.0
                                            elif L <= 50:
                                                Result = LinFmod(N,1.0,10.0,1,50,L,1)
                                            elif L <= 60:
                                                Result = LinFmod(CalcStat("StdProgDamage",50,N),1.0,1.33,50,60,L,1)
                                            elif L <= 65:
                                                Result = LinFmod(CalcStat("StdProgDamage",60,N),1.0,1.095,60,65,L,1)
                                            elif L <= 75:
                                                Result = LinFmod(CalcStat("StdProgDamage",65,N),1.0,1.33,65,75,L,1)
                                            elif L <= 85:
                                                Result = LinFmod(CalcStat("StdProgDamage",75,N),1.0,1.33,75,85,L,1)
                                            elif L <= 95:
                                                Result = LinFmod(CalcStat("StdProgDamage",85,N),1.0,1.33,85,95,L,1)
                                            elif L <= 100:
                                                Result = LinFmod(CalcStat("StdProgDamage",95,N),1.0,1.25,95,100,L,1)
                                            elif L <= 105:
                                                Result = LinFmod(CalcStat("StdProgDamage",100,N),1.0,1.25,100,105,L,1)
                                            elif L <= 115:
                                                Result = LinFmod(CalcStat("StdProgDamage",105,N),1.1,1.33,106,115,L,1)
                                            elif L <= 120:
                                                Result = LinFmod(CalcStat("StdProgDamage",115,N),1.1,1.25,116,120,L,1)
                                            elif L <= 130:
                                                Result = LinFmod(CalcStat("StdProgDamage",120,N),1.1,1.33,121,130,L,1)
                                            elif L <= 140:
                                                Result = LinFmod(CalcStat("StdProgDamage",130,N),1.1,1.5,131,140,L,1)
                                            elif L <= 150:
                                                Result = LinFmod(CalcStat("StdProgDamage",140,N),1.1,1.5,141,150,L,1)
                                            elif L <= 160:
                                                Result = LinFmod(CalcStat("StdProgDamage",150,N),1.1,1.5,151,160,L,1)
                                            else:
                                                Result = LinFmod(CalcStat("StdProgDamage",160,N),1.1,1.5,161,170,L,1)
                                        elif SN == 'STDPROGENERGY':
                                            if L <= 0:
                                                Result = 0.0
                                            elif L <= 50:
                                                Result = LinFmod(N,1.0,2.0,1,50,L,1)
                                            elif L <= 60:
                                                Result = LinFmod(CalcStat("StdProgEnergy",50,N),1.0,1.33,50,60,L,1)
                                            elif L <= 65:
                                                Result = LinFmod(CalcStat("StdProgEnergy",60,N),1.0,1.25,60,65,L,1)
                                            elif L <= 75:
                                                Result = LinFmod(CalcStat("StdProgEnergy",65,N),1.0,1.5,65,75,L,1)
                                            elif L <= 85:
                                                Result = LinFmod(CalcStat("StdProgEnergy",75,N),1.0,1.5,75,85,L,1)
                                            elif L <= 95:
                                                Result = LinFmod(CalcStat("StdProgEnergy",85,N),1.0,1.33,85,95,L,1)
                                            elif L <= 100:
                                                Result = LinFmod(CalcStat("StdProgEnergy",95,N),1.0,1.315,95,100,L,1)
                                            elif L <= 105:
                                                Result = LinFmod(CalcStat("StdProgEnergy",100,N),1.0,1.333,100,105,L,1)
                                            elif L <= 115:
                                                Result = LinFmod(CalcStat("StdProgEnergy",105,N),1.1,1.5,106,115,L,1)
                                            elif L <= 120:
                                                Result = LinFmod(CalcStat("StdProgEnergy",115,N),1.15,1.25,116,120,L,1)
                                            elif L <= 130:
                                                Result = LinFmod(CalcStat("StdProgEnergy",120,N),1.15,1.5,121,130,L,1)
                                            elif L <= 140:
                                                Result = LinFmod(CalcStat("StdProgEnergy",130,N),1.15,2.0,131,140,L,1)
                                            elif L <= 150:
                                                Result = LinFmod(CalcStat("StdProgEnergy",140,N),1.15,2.0,141,150,L,1)
                                            elif L <= 160:
                                                Result = LinFmod(CalcStat("StdProgEnergy",150,N),1.15,2.0,151,160,L,1)
                                            else:
                                                Result = LinFmod(CalcStat("StdProgEnergy",160,N),1.15,2.0,161,170,L,1)
                                    elif SN < 'STDPOWERH':
                                        if SN == 'STDMORALEL':
                                            Result = RoundDblUp(CalcStat("DirectHealth",L,8726.1/1200.0),0)
                                        elif SN == 'STDMORALEM':
                                            Result = RoundDblUp(CalcStat("DirectHealth",L,13093.057/1200.0),0)
                                        elif SN == 'STDPNTS':
                                            Result = ((1,50,60,65,75,85,95,100,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170),(1,50,60,65,75,85,95,100,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170))
                                    else:
                                        Result = EquSng(DecSng(CalcStat("DirectEnergy",L,47055.0/1200.0)))
                                else:
                                    Result = RoundDblUp(CalcStat("DirectHealth",L,17446.233/1200.0),0)
                            elif SN < 'SORCERESSCDHASPOWER':
                                if SN < 'SKILLPOWERCOST':
                                    if SN > 'SHADOWMIT':
                                        if SN == 'SHADOWMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                        elif SN == 'SHIELDBLOCK':
                                            Result = CalcStat("BPE",L,N*(80.0/42.0))
                                        elif SN == 'SHIELDBRAWLERBLOCK':
                                            Result = CalcStat("DwarfShieldBrwlBlock",L)
                                    elif SN < 'SHADOWMIT':
                                        if SN == 'RUNEKEEPERCDWILLTOTACMAS':
                                            Result = 3.0
                                        elif SN == 'RUNEKEEPERCDWILLTOTACMIT':
                                            Result = 1.0
                                    else:
                                        Result = CalcStat("DmgTypeMit",L,N)
                                elif SN > 'SKILLPOWERCOST':
                                    if SN > 'SORCERESSCANBLOCK':
                                        if SN == 'SORCERESSCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                        elif SN == 'SORCERESSCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'SORCERESSCDCALCTYPETACMIT':
                                            Result = 27
                                    elif SN < 'SORCERESSCANBLOCK':
                                        if SN == 'SKILLPOWERCOSTMOUNTED':
                                            Result = CalcStat("CombatDamageModEnergy",L,0.32*N)
                                        elif SN == 'SONGRESIST':
                                            Result = CalcStat("ResistAdd",L,N)
                                        elif SN == 'SONGRESISTT':
                                            Result = CalcStat("ResistAddT",L,N)
                                    else:
                                        Result = 1
                                else:
                                    if 141 <= L:
                                        Result = CalcStat("CombatDamageModEnergy",L,1.05*0.32*N)
                                    else:
                                        Result = CalcStat("CombatDamageModEnergy",L,0.32*N)
                            else:
                                Result = 1
                        else:
                            Result = 1.0
                    else:
                        if L <= 0:
                            Result = 0.0
                        elif L <= 50:
                            Result = LinFmod(N,1.0,7.5,1,50,L,1)
                        elif L <= 60:
                            Result = LinFmod(CalcStat("StdProgHealth",50,N),1.0,1.33,50,60,L,1)
                        elif L <= 65:
                            Result = LinFmod(CalcStat("StdProgHealth",60,N),1.0,1.25,60,65,L,1)
                        elif L <= 75:
                            Result = LinFmod(CalcStat("StdProgHealth",65,N),1.0,1.5,65,75,L,1)
                        elif L <= 85:
                            Result = LinFmod(CalcStat("StdProgHealth",75,N),1.0,1.5,75,85,L,1)
                        elif L <= 95:
                            Result = LinFmod(CalcStat("StdProgHealth",85,N),1.0,1.33,85,95,L,1)
                        elif L <= 100:
                            Result = LinFmod(CalcStat("StdProgHealth",95,N),1.0,1.5,95,100,L,1)
                        elif L <= 105:
                            Result = LinFmod(CalcStat("StdProgHealth",100,N),1.0,1.333,100,105,L,1)
                        elif L <= 115:
                            Result = LinFmod(CalcStat("StdProgHealth",105,N),1.1,1.5,106,115,L,1)
                        elif L <= 120:
                            Result = LinFmod(CalcStat("StdProgHealth",115,N),1.15,1.25,116,120,L,1)
                        elif L <= 130:
                            Result = LinFmod(CalcStat("StdProgHealth",120,N),1.15,1.5,121,130,L,1)
                        elif L <= 140:
                            Result = LinFmod(CalcStat("StdProgHealth",130,N),1.15,2.0,131,140,L,1)
                        elif L <= 150:
                            Result = LinFmod(CalcStat("StdProgHealth",140,N),1.15,2.0,141,150,L,1)
                        elif L <= 160:
                            Result = LinFmod(CalcStat("StdProgHealth",150,N),1.15,2.0,151,160,L,1)
                        else:
                            Result = LinFmod(CalcStat("StdProgHealth",160,N),1.15,2.0,161,170,L,1)
                elif SN < 'RUNEKEEPERCDBASEAGILITY':
                    if SN > 'PROGBHEALTH':
                        if SN < 'RESISTCI':
                            if SN > 'REPFINESSE':
                                if SN < 'REPVITALITYH':
                                    if SN > 'REPMIGHTL':
                                        if SN == 'REPMORALE':
                                            Result = LinInter(((1,50,85,105,120),(187.0,427.0,599.0,697.0,770.0)),L)
                                        elif SN == 'REPPOWER':
                                            Result = LinInter(((1,50,85,105,120),(94.0,212.0,296.0,344.0,380.0)),L)
                                        elif SN == 'REPTACMIT':
                                            Result = LinInter(((1,50,85,105,120),(675.0,1116.0,1431.0,1611.0,1746.0)),L)
                                    elif SN < 'REPMIGHTL':
                                        if SN == 'REPMAINH':
                                            Result = RoundDblDown(LinInter(((1,50,85,105,120),(80.0,153.0,206.0,236.0,258.0)),L),0)
                                        elif SN == 'REPMAINL':
                                            Result = RoundDblDown(LinInter(((1,50,85,105,120),(53.0,102.0,137.0,157.0,172.0)),L),0)
                                        elif SN == 'REPMIGHTH':
                                            Result = CalcStat("RepMainH",L)
                                    else:
                                        Result = CalcStat("RepMainL",L)
                                elif SN > 'REPVITALITYH':
                                    if SN > 'RESIST':
                                        if SN == 'RESISTADD':
                                            Result = CalcStat("Resist",L,N)
                                        elif SN == 'RESISTADDT':
                                            Result = CalcStat("ResistT",L,N)
                                        elif SN == 'RESISTC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("ResistCI",CalcStat("ResistCILvlFilter",L,N),N),2)
                                    elif SN < 'RESIST':
                                        if SN == 'REPVITALITYL':
                                            Result = CalcStat("RepMainL",L)
                                        elif SN == 'REPWILLH':
                                            Result = CalcStat("RepMainH",L)
                                        elif SN == 'REPWILLL':
                                            Result = CalcStat("RepMainL",L)
                                    else:
                                        Result = EquSng(StatLinInter("PntMPResist","ItemPntS","ResistPRatPB","AdjItemRat",L,N,2))
                                else:
                                    Result = CalcStat("RepMainH",L)
                            elif SN < 'REPFINESSE':
                                if SN < 'REAVERCDCALCTYPETACMIT':
                                    if SN > 'RACENAME':
                                        if SN == 'REAVERCANBLOCK':
                                            Result = 1
                                        elif SN == 'REAVERCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                        elif SN == 'REAVERCDCALCTYPENONPHYMIT':
                                            Result = 14
                                    elif SN < 'RACENAME':
                                        if SN == 'PROGBMAIN':
                                            Result = CalcStat("StdProgRatings",L,1.75)
                                        elif SN == 'PROGBMAINOLD':
                                            Result = CalcStat("StdProgRatingsOld",L,1.75)
                                    else:
                                        Result = TranslateValue((6,7,12,23,27,39,65,66,73,81,114,117,120,125),("Uruk","Orc","Spider","Man","Critter","Angmarim","Elf","Warg","Dwarf","Hobbit","Beorning","HighElf","StoutAxe","RiverHobbit",""),L)
                                elif SN > 'REAVERCDCALCTYPETACMIT':
                                    if SN > 'REPCRITDEF':
                                        if SN == 'REPCRITHIT':
                                            Result = LinInter(((1,50,85,105,120),(300.0,496.0,636.0,716.0,776.0)),L)
                                        elif SN == 'REPFATEH':
                                            Result = CalcStat("RepMainH",L)
                                        elif SN == 'REPFATEL':
                                            Result = CalcStat("RepMainL",L)
                                    elif SN < 'REPCRITDEF':
                                        if SN == 'REAVERCDHASPOWER':
                                            Result = 1
                                        elif SN == 'REPAGILITYH':
                                            Result = CalcStat("RepMainH",L)
                                        elif SN == 'REPAGILITYL':
                                            Result = CalcStat("RepMainL",L)
                                    else:
                                        Result = LinInter(((1,50,85,105,120),(900.0,1488.0,1908.0,2148.0,2328.0)),L)
                                else:
                                    Result = 27
                            else:
                                Result = LinInter(((1,50,85,105,120),(322.0,557.0,749.9477,859.1634,939.2549)),L)
                        elif SN > 'RESISTCI':
                            if SN > 'RIVERHOBBITRDTRAITWILL':
                                if SN < 'RUNEKEEPERCDAGILITYTOCRITHIT':
                                    if SN > 'RIVHOBSLIPPERYAGILITY':
                                        if SN == 'RIVHOBSWIMMERFROSTMITP':
                                            Result = 1.0
                                        elif SN == 'RKDETERMINATIONWILL':
                                            Result = CalcStat("WillT",L,CalcStat("Trait567810Choice",N)*0.4)
                                        elif SN == 'RKFORTUNESMILESFATE':
                                            Result = CalcStat("FateT",L,CalcStat("Trait12345Choice",N)*0.4)
                                    elif SN < 'RIVHOBSLIPPERYAGILITY':
                                        if SN == 'RIVHOBHARDYHOLBMORALE':
                                            Result = CalcStat("MoraleT",L,1.0)
                                        elif SN == 'RIVHOBSECLUSIONWILL':
                                            Result = -CalcStat("WillT",L,0.4)
                                        elif SN == 'RIVHOBSEENWORLDWILL':
                                            Result = CalcStat("WillT",L,1.0)
                                    else:
                                        Result = CalcStat("AgilityT",L,1.0)
                                elif SN > 'RUNEKEEPERCDAGILITYTOCRITHIT':
                                    if SN > 'RUNEKEEPERCDARMOURTOCOMPHYMIT':
                                        if SN == 'RUNEKEEPERCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                        elif SN == 'RUNEKEEPERCDARMOURTOTACMIT':
                                            Result = 0.2
                                        elif SN == 'RUNEKEEPERCDARMOURTYPE':
                                            Result = 1
                                    elif SN < 'RUNEKEEPERCDARMOURTOCOMPHYMIT':
                                        if SN == 'RUNEKEEPERCDAGILITYTOEVADE':
                                            Result = 1.0
                                        elif SN == 'RUNEKEEPERCDAGILITYTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'RUNEKEEPERCDAGILITYTOTACMAS':
                                            Result = 2.0
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 2.0
                            elif SN < 'RIVERHOBBITRDTRAITWILL':
                                if SN < 'RESISTPRATPCAPR':
                                    if SN > 'RESISTPRATPA':
                                        if SN == 'RESISTPRATPB':
                                            Result = CalcStat("BRatExtra",L)
                                        elif SN == 'RESISTPRATPC':
                                            Result = 0.5
                                        elif SN == 'RESISTPRATPCAP':
                                            Result = 50.0
                                    elif SN < 'RESISTPRATPA':
                                        if SN == 'RESISTCILVLFILTER':
                                            Result = TranslateValue((0.0,),(565,),N)
                                        elif SN == 'RESISTPPRAT':
                                            Result = CalcRatAB(CalcStat("ResistPRatPA",L),CalcStat("ResistPRatPB",L),CalcStat("ResistPRatPCapR",L),N)
                                        elif SN == 'RESISTPRATP':
                                            Result = CalcPercAB(CalcStat("ResistPRatPA",L),CalcStat("ResistPRatPB",L),CalcStat("ResistPRatPCap",L),N)
                                    else:
                                        Result = 150.0
                                elif SN > 'RESISTPRATPCAPR':
                                    if SN > 'RIVERHOBBITRDPSVTWONAME':
                                        if SN == 'RIVERHOBBITRDTRAITAGILITY':
                                            Result = CalcStat("RivHobSlipperyAgility",L)
                                        elif SN == 'RIVERHOBBITRDTRAITFROSTMITP':
                                            Result = CalcStat("RivHobSwimmerFrostMitP",L)
                                        elif SN == 'RIVERHOBBITRDTRAITMORALE':
                                            Result = CalcStat("RivHobHardyHolbMorale",L)
                                    elif SN < 'RIVERHOBBITRDPSVTWONAME':
                                        if SN == 'RESISTT':
                                            Result = EquSng(StatLinInter("PntMPResist","TraitPntS","ResistPRatPB","AdjTraitRat",L,N,2))
                                        elif SN == 'RIVERHOBBITRDPSVONENAME':
                                            Result = "Seen the World"
                                        elif SN == 'RIVERHOBBITRDPSVONEWILL':
                                            Result = CalcStat("RivHobSeenWorldWill",L)
                                    else:
                                        Result = ""
                                else:
                                    Result = CalcStat("ResistPRatPB",L)*CalcStat("ResistPRatPC",L)
                            else:
                                Result = CalcStat("RivHobSeclusionWill",L)
                        else:
                            Result = RoundDblLotro(StatLinInter("PntMPResistC","ItemPntS","ResistPRatPB","AdjCreepExtra",L,N))
                    elif SN < 'PROGBHEALTH':
                        if SN < 'PNTMPINHEAL':
                            if SN > 'PNTMPCRITDEF':
                                if SN < 'PNTMPFINESSE':
                                    if SN > 'PNTMPDMGTYPEMIT':
                                        if SN == 'PNTMPDMGTYPEMITT':
                                            Result = 0.05
                                        elif SN == 'PNTMPFATE':
                                            Result = 2.5
                                        elif SN == 'PNTMPFELLWMIT':
                                            Result = 0.016
                                    elif SN < 'PNTMPDMGTYPEMIT':
                                        if SN == 'PNTMPCRITDEFC':
                                            Result = 0.0165165
                                        elif SN == 'PNTMPCRITHIT':
                                            Result = 20.0/1200.0
                                        elif SN == 'PNTMPCRITHITC':
                                            Result = 0.01651
                                    else:
                                        Result = 0.02
                                elif SN > 'PNTMPFINESSE':
                                    if SN > 'PNTMPICMRC':
                                        if SN == 'PNTMPICMRDEBUFFT':
                                            Result = 0.076
                                        elif SN == 'PNTMPICPR':
                                            Result = 0.125
                                        elif SN == 'PNTMPICPRC':
                                            Result = 0.019
                                    elif SN < 'PNTMPICMRC':
                                        if SN == 'PNTMPFINESSEC':
                                            Result = 0.0165165
                                        elif SN == 'PNTMPFINESSET':
                                            Result = 0.03
                                        elif SN == 'PNTMPICMR':
                                            Result = 0.03
                                    else:
                                        Result = 0.0194
                                else:
                                    Result = 40.0/1200.0
                            elif SN < 'PNTMPCRITDEF':
                                if SN < 'PNTMPARMOURC':
                                    if SN > 'PLAYERBASEEVADE':
                                        if SN == 'PLAYERBASEPARRY':
                                            Result = 3.0
                                        elif SN == 'PLAYERBASEPHYMAS':
                                            Result = 1.0
                                        elif SN == 'PLAYERBASETACMAS':
                                            Result = 1.0
                                    elif SN < 'PLAYERBASEEVADE':
                                        if SN == 'PHYRESIST':
                                            Result = CalcStat("ResistAdd",L,N)
                                        elif SN == 'PHYRESISTT':
                                            Result = CalcStat("ResistAddT",L,N)
                                    else:
                                        Result = 1.0
                                elif SN > 'PNTMPARMOURC':
                                    if SN > 'PNTMPBPE':
                                        if SN == 'PNTMPBPEC':
                                            Result = 0.0165165
                                        elif SN == 'PNTMPCLASSBASEICPR':
                                            Result = 0.15
                                        elif SN == 'PNTMPCLASSBASENCPR':
                                            Result = 0.5
                                    elif SN < 'PNTMPBPE':
                                        if SN == 'PNTMPARMOURPENT':
                                            Result = 0.06
                                        elif SN == 'PNTMPARMOURT':
                                            Result = 25.0/1200.0
                                        elif SN == 'PNTMPARMOURVIRTUES':
                                            Result = 0.02
                                    else:
                                        Result = 0.035
                                else:
                                    Result = 0.0165165
                            else:
                                Result = 40.0/1200.0
                        elif SN > 'PNTMPINHEAL':
                            if SN > 'PNTMPPOWERT':
                                if SN < 'POISONRESIST':
                                    if SN > 'PNTMPTACMITC':
                                        if SN == 'PNTMPVITALITY':
                                            Result = 0.35
                                        elif SN == 'PNTMPVITALITYC':
                                            Result = 0.329
                                        elif SN == 'PNTMPVITALITYT':
                                            Result = 0.45
                                    elif SN < 'PNTMPTACMITC':
                                        if SN == 'PNTMPRESIST':
                                            Result = 0.03
                                        elif SN == 'PNTMPRESISTC':
                                            Result = 0.01651
                                        elif SN == 'PNTMPTACMIT':
                                            Result = 0.03
                                    else:
                                        Result = 0.0165165
                                elif SN > 'POISONRESIST':
                                    if SN > 'PROGBDAMAGE':
                                        if SN == 'PROGBDAMAGENOIMP':
                                            Result = StatLinInter("","TraitPntSVital","ProgBDamage","ProgBDamageNoImpAdj",L,N)
                                        elif SN == 'PROGBDAMAGENOIMPADJ':
                                            if L <= 50:
                                                Result = LinFmod(1.0,1.25,3.0,1,50,L)
                                            elif L <= 100:
                                                Result = LinFmod(1.0,3.0,4.5,50,100,L)
                                            else:
                                                Result = 4.5+(L-100)*0.0125
                                        elif SN == 'PROGBENERGY':
                                            Result = CalcStat("StdProgEnergy",L,2.0)
                                    elif SN < 'PROGBDAMAGE':
                                        if SN == 'POISONRESISTT':
                                            Result = CalcStat("ResistAddT",L,N)
                                        elif SN == 'POWER':
                                            Result = EquSng(StatLinInter("PntMPPower","ItemPntSVital","ProgBEnergy","",L,N,2))
                                        elif SN == 'POWERT':
                                            Result = EquSng(StatLinInter("PntMPPowerT","TraitPntSVital","ProgBEnergy","",L,N,2))
                                    else:
                                        Result = CalcStat("StdProgDamage",L,2.0)
                                else:
                                    Result = CalcStat("ResistAdd",L,N)
                            elif SN < 'PNTMPPOWERT':
                                if SN < 'PNTMPMORALEVIRTUES':
                                    if SN > 'PNTMPMASTERY':
                                        if SN == 'PNTMPMASTERYC':
                                            Result = 0.01651
                                        elif SN == 'PNTMPMITIGATION':
                                            Result = 28.0/1200.0
                                        elif SN == 'PNTMPMORALE':
                                            Result = 2.0
                                    elif SN < 'PNTMPMASTERY':
                                        if SN == 'PNTMPMAIN':
                                            Result = 0.5
                                        elif SN == 'PNTMPMAINC':
                                            Result = 0.16516
                                    else:
                                        Result = 17.0/1200.0
                                elif SN > 'PNTMPMORALEVIRTUES':
                                    if SN > 'PNTMPOUTHEAL':
                                        if SN == 'PNTMPPHYMIT':
                                            Result = 0.03
                                        elif SN == 'PNTMPPHYMITC':
                                            Result = 0.0165165
                                        elif SN == 'PNTMPPOWER':
                                            Result = 2.0
                                    elif SN < 'PNTMPOUTHEAL':
                                        if SN == 'PNTMPNCMR':
                                            Result = 0.3
                                        elif SN == 'PNTMPNCPR':
                                            Result = 1.0
                                        elif SN == 'PNTMPORCCMIT':
                                            Result = 0.016
                                    else:
                                        Result = 0.025
                                else:
                                    Result = 1.5
                            else:
                                Result = 1.333
                        else:
                            Result = 40.0/1200.0
                    else:
                        Result = CalcStat("StdProgHealth",L,4.0)
                else:
                    Result = CalcStat("ClassBaseAgilityL",L)
            elif SN < 'PHYMITT':
                if SN < 'PARRYT':
                    if SN > 'MINTOTVITALITYSEL':
                        if SN < 'NCPRT':
                            if SN > 'MITLIGHTPRATPCAPR':
                                if SN < 'MNTENDURANCE':
                                    if SN > 'MITMEDIUMPRATPB':
                                        if SN == 'MITMEDIUMPRATPC':
                                            Result = 0.5
                                        elif SN == 'MITMEDIUMPRATPCAP':
                                            Result = 50.0
                                        elif SN == 'MITMEDIUMPRATPCAPR':
                                            Result = CalcStat("MitMediumPRatPB",L)*CalcStat("MitMediumPRatPC",L)
                                    elif SN < 'MITMEDIUMPRATPB':
                                        if SN == 'MITMEDIUMPPRAT':
                                            Result = CalcRatAB(CalcStat("MitMediumPRatPA",L),CalcStat("MitMediumPRatPB",L),CalcStat("MitMediumPRatPCapR",L),N)
                                        elif SN == 'MITMEDIUMPRATP':
                                            Result = CalcPercAB(CalcStat("MitMediumPRatPA",L),CalcStat("MitMediumPRatPB",L),CalcStat("MitMediumPRatPCap",L),N)
                                        elif SN == 'MITMEDIUMPRATPA':
                                            Result = 150.0
                                    else:
                                        Result = CalcStat("BRatMitMedium",L)
                                elif SN > 'MNTENDURANCE':
                                    if SN > 'N':
                                        if SN == 'NCMR':
                                            Result = EquSng(StatLinInter("PntMPNCMR","ItemPntSVital","ProgBHealth","",L,N,3))
                                        elif SN == 'NCMRT':
                                            Result = EquSng(StatLinInter("PntMPNCMR","TraitPntSVital","ProgBHealth","",L,N,3))
                                        elif SN == 'NCPR':
                                            Result = EquSng(StatLinInter("PntMPNCPR","ItemPntSVital","ProgBEnergy","",L,N))
                                    elif SN < 'N':
                                        if SN == 'MNTENDURANCET':
                                            Result = CalcStat("MoraleT",L,N)
                                        elif SN == 'MORALE':
                                            Result = EquSng(StatLinInter("PntMPMorale","ItemPntSVital","ProgBHealth","AdjItemHealth",L,N,2))
                                        elif SN == 'MORALET':
                                            Result = EquSng(StatLinInter("PntMPMorale","TraitPntSVital","ProgBHealth","AdjTraitHealth",L,N,2))
                                    else:
                                        Result = N
                                else:
                                    Result = CalcStat("Morale",L,N)
                            elif SN < 'MITLIGHTPRATPCAPR':
                                if SN < 'MITHEAVYPRATPCAPR':
                                    if SN > 'MITHEAVYPRATPA':
                                        if SN == 'MITHEAVYPRATPB':
                                            Result = CalcStat("BRatMitHeavy",L)
                                        elif SN == 'MITHEAVYPRATPC':
                                            Result = 0.5
                                        elif SN == 'MITHEAVYPRATPCAP':
                                            Result = 60.0
                                    elif SN < 'MITHEAVYPRATPA':
                                        if SN == 'MITHEAVYPPRAT':
                                            Result = CalcRatAB(CalcStat("MitHeavyPRatPA",L),CalcStat("MitHeavyPRatPB",L),CalcStat("MitHeavyPRatPCapR",L),N)
                                        elif SN == 'MITHEAVYPRATP':
                                            Result = CalcPercAB(CalcStat("MitHeavyPRatPA",L),CalcStat("MitHeavyPRatPB",L),CalcStat("MitHeavyPRatPCap",L),N)
                                    else:
                                        Result = 180.0
                                elif SN > 'MITHEAVYPRATPCAPR':
                                    if SN > 'MITLIGHTPRATPA':
                                        if SN == 'MITLIGHTPRATPB':
                                            Result = CalcStat("BRatMitLight",L)
                                        elif SN == 'MITLIGHTPRATPC':
                                            Result = 0.5
                                        elif SN == 'MITLIGHTPRATPCAP':
                                            Result = 40.0
                                    elif SN < 'MITLIGHTPRATPA':
                                        if SN == 'MITIGATION':
                                            Result = EquSng(StatLinInter("PntMPMitigation","ItemPntS","MitMediumPRatPB","AdjItemMit",L,N,2))
                                        elif SN == 'MITLIGHTPPRAT':
                                            Result = CalcRatAB(CalcStat("MitLightPRatPA",L),CalcStat("MitLightPRatPB",L),CalcStat("MitLightPRatPCapR",L),N)
                                        elif SN == 'MITLIGHTPRATP':
                                            Result = CalcPercAB(CalcStat("MitLightPRatPA",L),CalcStat("MitLightPRatPB",L),CalcStat("MitLightPRatPCap",L),N)
                                    else:
                                        Result = 120.0
                                else:
                                    Result = CalcStat("MitHeavyPRatPB",L)*CalcStat("MitHeavyPRatPC",L)
                            else:
                                Result = CalcStat("MitLightPRatPB",L)*CalcStat("MitLightPRatPC",L)
                        elif SN > 'NCPRT':
                            if SN > 'OUTHEALPRATPB':
                                if SN < 'PARRYPBONUS':
                                    if SN > 'OUTHEALT':
                                        if SN == 'PARRY':
                                            Result = CalcStat("BPE",L,N)
                                        elif SN == 'PARRYC':
                                            Result = CalcStat("BPEC",L,N)
                                        elif SN == 'PARRYCI':
                                            Result = CalcStat("BPECI",L,N)
                                    elif SN < 'OUTHEALT':
                                        if SN == 'OUTHEALPRATPC':
                                            Result = 0.5
                                        elif SN == 'OUTHEALPRATPCAP':
                                            Result = 70.0
                                        elif SN == 'OUTHEALPRATPCAPR':
                                            Result = CalcStat("OutHealPRatPB",L)*CalcStat("OutHealPRatPC",L)
                                    else:
                                        Result = EquSng(StatLinInter("PntMPOutHeal","TraitPntS","OutHealPRatPB","AdjTraitRat",L,N,2))
                                elif SN > 'PARRYPBONUS':
                                    if SN > 'PARRYPRATPB':
                                        if SN == 'PARRYPRATPC':
                                            Result = CalcStat("BPEPRatPC",L)
                                        elif SN == 'PARRYPRATPCAP':
                                            Result = CalcStat("BPEPRatPCap",L)
                                        elif SN == 'PARRYPRATPCAPR':
                                            Result = CalcStat("BPEPRatPCapR",L)
                                    elif SN < 'PARRYPRATPB':
                                        if SN == 'PARRYPPRAT':
                                            Result = CalcStat("BPEPPRat",L,N)
                                        elif SN == 'PARRYPRATP':
                                            Result = CalcStat("BPEPRatP",L,N)
                                        elif SN == 'PARRYPRATPA':
                                            Result = CalcStat("BPEPRatPA",L)
                                    else:
                                        Result = CalcStat("BPEPRatPB",L)
                                else:
                                    Result = CalcStat("BPEPBonus",L)
                            elif SN < 'OUTHEALPRATPB':
                                if SN < 'OUTDMGPRATPB':
                                    if SN > 'ORCCMITT':
                                        if SN == 'OUTDMGPPRAT':
                                            Result = CalcRatAB(CalcStat("OutDmgPRatPA",L),CalcStat("OutDmgPRatPB",L),CalcStat("OutDmgPRatPCapR",L),N)
                                        elif SN == 'OUTDMGPRATP':
                                            Result = CalcPercAB(CalcStat("OutDmgPRatPA",L),CalcStat("OutDmgPRatPB",L),CalcStat("OutDmgPRatPCap",L),N)
                                        elif SN == 'OUTDMGPRATPA':
                                            Result = 600.0
                                    elif SN < 'ORCCMITT':
                                        if SN == 'OFFSET':
                                            Result = L+N
                                        elif SN == 'ORCCMIT':
                                            Result = EquSng(StatLinInter("PntMPOrcCMit","ItemPntS","MitMediumPRatPB","AdjItemMit",L,N,2))
                                    else:
                                        Result = EquSng(StatLinInter("PntMPOrcCMit","TraitPntS","MitMediumPRatPB","AdjTraitMit",L,N,2))
                                elif SN > 'OUTDMGPRATPB':
                                    if SN > 'OUTHEAL':
                                        if SN == 'OUTHEALPPRAT':
                                            Result = CalcRatAB(CalcStat("OutHealPRatPA",L),CalcStat("OutHealPRatPB",L),CalcStat("OutHealPRatPCapR",L),N)
                                        elif SN == 'OUTHEALPRATP':
                                            Result = CalcPercAB(CalcStat("OutHealPRatPA",L),CalcStat("OutHealPRatPB",L),CalcStat("OutHealPRatPCap",L),N)
                                        elif SN == 'OUTHEALPRATPA':
                                            Result = 210.0
                                    elif SN < 'OUTHEAL':
                                        if SN == 'OUTDMGPRATPC':
                                            Result = 0.5
                                        elif SN == 'OUTDMGPRATPCAP':
                                            Result = 200.0
                                        elif SN == 'OUTDMGPRATPCAPR':
                                            Result = CalcStat("OutDmgPRatPB",L)*CalcStat("OutDmgPRatPC",L)
                                    else:
                                        Result = EquSng(StatLinInter("PntMPOutHeal","ItemPntS","OutHealPRatPB","AdjItemRat",L,N,2))
                                else:
                                    Result = CalcStat("BRatExtra",L)
                            else:
                                Result = CalcStat("BRatOutHeal",L)
                        else:
                            Result = EquSng(StatLinInter("PntMPNCPR","TraitPntSVital","ProgBEnergy","",L,N))
                    elif SN < 'MINTOTVITALITYSEL':
                        if SN < 'MINSTRELCDFATETONCPR':
                            if SN > 'MINSTRELCDBASEAGILITY':
                                if SN < 'MINSTRELCDBASEPOWER':
                                    if SN > 'MINSTRELCDBASEMIGHT':
                                        if SN == 'MINSTRELCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                        elif SN == 'MINSTRELCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRL",L)
                                        elif SN == 'MINSTRELCDBASENCPR':
                                            Result = CalcStat("ClassBaseNCPR",L)
                                    elif SN < 'MINSTRELCDBASEMIGHT':
                                        if SN == 'MINSTRELCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                        elif SN == 'MINSTRELCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRL",L)
                                        elif SN == 'MINSTRELCDBASEICPR':
                                            Result = CalcStat("ClassBaseICPR",L)
                                    else:
                                        Result = CalcStat("ClassBaseMightL",L)
                                elif SN > 'MINSTRELCDBASEPOWER':
                                    if SN > 'MINSTRELCDCALCTYPENONPHYMIT':
                                        if SN == 'MINSTRELCDCALCTYPETACMIT':
                                            Result = 25
                                        elif SN == 'MINSTRELCDCANBLOCK':
                                            if 20 <= L:
                                                Result = 1
                                        elif SN == 'MINSTRELCDFATETOICPR':
                                            Result = 0.015
                                    elif SN < 'MINSTRELCDCALCTYPENONPHYMIT':
                                        if SN == 'MINSTRELCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                        elif SN == 'MINSTRELCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillH",L)
                                        elif SN == 'MINSTRELCDCALCTYPECOMPHYMIT':
                                            Result = 12
                                    else:
                                        Result = 12
                                else:
                                    Result = CalcStat("ClassBasePower",L)
                            elif SN < 'MINSTRELCDBASEAGILITY':
                                if SN < 'MINSTRELCDAGILITYTOCRITHIT':
                                    if SN > 'MINECHOESBATTLECRITDEF':
                                        if SN == 'MINECHOESBATTLERESIST':
                                            Result = -CalcStat("SongResistT",L,1.0)
                                        elif SN == 'MINENDMORALE':
                                            Result = CalcStat("MoraleT",L,CalcStat("Trait12345Choice",N)*0.8)
                                        elif SN == 'MINPIERCINGBALFINESSE':
                                            Result = CalcStat("FinesseT",L,CalcStat("Trait12345Choice",N)*0.4)
                                    elif SN < 'MINECHOESBATTLECRITDEF':
                                        if SN == 'MINCOMPOSURETACMIT':
                                            Result = CalcStat("TacMitT",L,1.0)
                                        elif SN == 'MINCOURAGERESIST':
                                            Result = CalcStat("FearResistT",L,1.0)
                                    else:
                                        Result = -CalcStat("CritDefT",L,2.0)
                                elif SN > 'MINSTRELCDAGILITYTOCRITHIT':
                                    if SN > 'MINSTRELCDARMOURTOCOMPHYMIT':
                                        if SN == 'MINSTRELCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                        elif SN == 'MINSTRELCDARMOURTOTACMIT':
                                            Result = 0.2
                                        elif SN == 'MINSTRELCDARMOURTYPE':
                                            Result = 1
                                    elif SN < 'MINSTRELCDARMOURTOCOMPHYMIT':
                                        if SN == 'MINSTRELCDAGILITYTOEVADE':
                                            Result = 1.0
                                        elif SN == 'MINSTRELCDAGILITYTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'MINSTRELCDAGILITYTOTACMAS':
                                            Result = 2.0
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 2.0
                            else:
                                Result = CalcStat("ClassBaseAgilityM",L)
                        elif SN > 'MINSTRELCDFATETONCPR':
                            if SN > 'MINSTRELCDWILLTOEVADE':
                                if SN < 'MINTOTCRITHITSEL':
                                    if SN > 'MINSTRELCDWILLTOTACMIT':
                                        if SN == 'MINTACMAS':
                                            Result = CalcStat("TacMasT",L,CalcStat("Trait123455Choice",N)*0.4)
                                        elif SN == 'MINTIMEECHOESBATTLERESIST':
                                            Result = -CalcStat("SongResistT",L,0.6)
                                        elif SN == 'MINTOTCRITHIT':
                                            Result = CalcStat("CritHitT",L,CalcStat("MinToTCritHitSel",N))
                                    elif SN < 'MINSTRELCDWILLTOTACMIT':
                                        if SN == 'MINSTRELCDWILLTOPHYMIT':
                                            Result = 1.0
                                        elif SN == 'MINSTRELCDWILLTORESIST':
                                            Result = 1.0
                                        elif SN == 'MINSTRELCDWILLTOTACMAS':
                                            Result = 3.0
                                    else:
                                        Result = 1.0
                                elif SN > 'MINTOTCRITHITSEL':
                                    if SN > 'MINTOTFINESSESEL':
                                        if SN == 'MINTOTRESIST':
                                            Result = CalcStat("ResistT",L,CalcStat("MinToTResistSel",N))
                                        elif SN == 'MINTOTRESISTSEL':
                                            if 1 <= L <= 5:
                                                Result = DataTableValue((0.0,0.2,0.3,0.4,0.5),L)
                                        elif SN == 'MINTOTVITALITY':
                                            Result = CalcStat("VitalityT",L,CalcStat("MinToTVitalitySel",N))
                                    elif SN < 'MINTOTFINESSESEL':
                                        if SN == 'MINTOTFATE':
                                            Result = CalcStat("FateT",L,CalcStat("MinToTFateSel",N))
                                        elif SN == 'MINTOTFATESEL':
                                            if 1 <= L <= 5:
                                                Result = DataTableValue((0.2,0.3,0.4,0.5,0.6),L)
                                        elif SN == 'MINTOTFINESSE':
                                            Result = CalcStat("FinesseT",L,CalcStat("MinToTFinesseSel",N))
                                    else:
                                        if 1 <= L <= 5:
                                            Result = DataTableValue((0.0,0.0,0.2,0.4,0.6),L)
                                else:
                                    if 1 <= L <= 5:
                                        Result = DataTableValue((0.0,0.0,0.0,0.4,0.6),L)
                            elif SN < 'MINSTRELCDWILLTOEVADE':
                                if SN < 'MINSTRELCDPHYMITTOCOMPHYMIT':
                                    if SN > 'MINSTRELCDMIGHTTOCRITHIT':
                                        if SN == 'MINSTRELCDMIGHTTOOUTHEAL':
                                            Result = 2.0
                                        elif SN == 'MINSTRELCDMIGHTTOTACMAS':
                                            Result = 2.0
                                        elif SN == 'MINSTRELCDMIGHTTOTACMIT':
                                            Result = 1.0
                                    elif SN < 'MINSTRELCDMIGHTTOCRITHIT':
                                        if SN == 'MINSTRELCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'MINSTRELCDHASPOWER':
                                            Result = 1
                                    else:
                                        Result = 1.0
                                elif SN > 'MINSTRELCDPHYMITTOCOMPHYMIT':
                                    if SN > 'MINSTRELCDVITALITYTOMORALE':
                                        if SN == 'MINSTRELCDVITALITYTONCMR':
                                            Result = 0.12
                                        elif SN == 'MINSTRELCDWILLTOBLOCK':
                                            Result = 1.0
                                        elif SN == 'MINSTRELCDWILLTOCRITHIT':
                                            Result = 1.0
                                    elif SN < 'MINSTRELCDVITALITYTOMORALE':
                                        if SN == 'MINSTRELCDPHYMITTONONPHYMIT':
                                            Result = 1.0
                                        elif SN == 'MINSTRELCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'MINSTRELCDVITALITYTOICMR':
                                            Result = 0.012
                                    else:
                                        Result = 4.5
                                else:
                                    Result = 1.0
                            else:
                                Result = 1.0
                        else:
                            Result = 0.15
                    else:
                        if 1 <= L <= 5:
                            Result = DataTableValue((0.0,0.0,0.0,0.0,0.4),L)
                elif SN > 'PARRYT':
                    if SN > 'PARTPARRYMITPBONUS':
                        if SN < 'PHYMASC':
                            if SN > 'PARTPARRYPRATPCAPR':
                                if SN < 'PHYDMGPPRAT':
                                    if SN > 'PERKPHYMIT':
                                        if SN == 'PERKPOWER':
                                            if 1 <= L <= 4:
                                                Result = DataTableValue((10.0,20.0,30.0,40.0),L)
                                        elif SN == 'PERKTACMIT':
                                            Result = CalcStat("TacMitT",L,0.2*N)
                                        elif SN == 'PHYDMGPBONUS':
                                            Result = CalcStat("OutDmgPBonus",L)
                                    elif SN < 'PERKPHYMIT':
                                        if SN == 'PERKMORALE':
                                            if 1 <= L <= 4:
                                                Result = DataTableValue((10.0,20.0,30.0,40.0),L)
                                        elif SN == 'PERKNCMR':
                                            Result = CalcStat("FoodNCMRL",L)
                                        elif SN == 'PERKNCPR':
                                            Result = CalcStat("FoodNCPRL",L)
                                    else:
                                        Result = CalcStat("PhyMitT",L,0.2*N)
                                elif SN > 'PHYDMGPPRAT':
                                    if SN > 'PHYDMGPRATPC':
                                        if SN == 'PHYDMGPRATPCAP':
                                            Result = CalcStat("OutDmgPRatPCap",L)
                                        elif SN == 'PHYDMGPRATPCAPR':
                                            Result = CalcStat("OutDmgPRatPCapR",L)
                                        elif SN == 'PHYMAS':
                                            Result = CalcStat("Mastery",L,N)
                                    elif SN < 'PHYDMGPRATPC':
                                        if SN == 'PHYDMGPRATP':
                                            Result = CalcStat("OutDmgPRatP",L,N)
                                        elif SN == 'PHYDMGPRATPA':
                                            Result = CalcStat("OutDmgPRatPA",L)
                                        elif SN == 'PHYDMGPRATPB':
                                            Result = CalcStat("OutDmgPRatPB",L)
                                    else:
                                        Result = CalcStat("OutDmgPRatPC",L)
                                else:
                                    Result = CalcStat("OutDmgPPRat",L,N)
                            elif SN < 'PARTPARRYPRATPCAPR':
                                if SN < 'PARTPARRYMITPRATPCAPR':
                                    if SN > 'PARTPARRYMITPRATPA':
                                        if SN == 'PARTPARRYMITPRATPB':
                                            Result = CalcStat("PartMitPRatPB",L)
                                        elif SN == 'PARTPARRYMITPRATPC':
                                            Result = CalcStat("PartMitPRatPC",L)
                                        elif SN == 'PARTPARRYMITPRATPCAP':
                                            Result = CalcStat("PartMitPRatPCap",L)
                                    elif SN < 'PARTPARRYMITPRATPA':
                                        if SN == 'PARTPARRYMITPPRAT':
                                            Result = CalcStat("PartMitPPRat",L,N)
                                        elif SN == 'PARTPARRYMITPRATP':
                                            Result = CalcStat("PartMitPRatP",L,N)
                                    else:
                                        Result = CalcStat("PartMitPRatPA",L)
                                elif SN > 'PARTPARRYMITPRATPCAPR':
                                    if SN > 'PARTPARRYPRATPA':
                                        if SN == 'PARTPARRYPRATPB':
                                            Result = CalcStat("PartBPEPRatPB",L)
                                        elif SN == 'PARTPARRYPRATPC':
                                            Result = CalcStat("PartBPEPRatPC",L)
                                        elif SN == 'PARTPARRYPRATPCAP':
                                            Result = CalcStat("PartBPEPRatPCap",L)
                                    elif SN < 'PARTPARRYPRATPA':
                                        if SN == 'PARTPARRYPBONUS':
                                            Result = CalcStat("PartBPEPBonus",L)
                                        elif SN == 'PARTPARRYPPRAT':
                                            Result = CalcStat("PartBPEPPRat",L,N)
                                        elif SN == 'PARTPARRYPRATP':
                                            Result = CalcStat("PartBPEPRatP",L,N)
                                    else:
                                        Result = CalcStat("PartBPEPRatPA",L)
                                else:
                                    Result = CalcStat("PartMitPRatPCapR",L)
                            else:
                                Result = CalcStat("PartBPEPRatPCapR",L)
                        elif SN > 'PHYMASC':
                            if SN > 'PHYMITLPBONUS':
                                if SN < 'PHYMITMPBONUS':
                                    if SN > 'PHYMITLPRATPB':
                                        if SN == 'PHYMITLPRATPC':
                                            Result = CalcStat("MitLightPRatPC",L)
                                        elif SN == 'PHYMITLPRATPCAP':
                                            Result = CalcStat("MitLightPRatPCap",L)
                                        elif SN == 'PHYMITLPRATPCAPR':
                                            Result = CalcStat("MitLightPRatPCapR",L)
                                    elif SN < 'PHYMITLPRATPB':
                                        if SN == 'PHYMITLPPRAT':
                                            Result = CalcStat("MitLightPPRat",L,N)
                                        elif SN == 'PHYMITLPRATP':
                                            Result = CalcStat("MitLightPRatP",L,N)
                                        elif SN == 'PHYMITLPRATPA':
                                            Result = CalcStat("MitLightPRatPA",L)
                                    else:
                                        Result = CalcStat("MitLightPRatPB",L)
                                elif SN > 'PHYMITMPBONUS':
                                    if SN > 'PHYMITMPRATPB':
                                        if SN == 'PHYMITMPRATPC':
                                            Result = CalcStat("MitMediumPRatPC",L)
                                        elif SN == 'PHYMITMPRATPCAP':
                                            Result = CalcStat("MitMediumPRatPCap",L)
                                        elif SN == 'PHYMITMPRATPCAPR':
                                            Result = CalcStat("MitMediumPRatPCapR",L)
                                    elif SN < 'PHYMITMPRATPB':
                                        if SN == 'PHYMITMPPRAT':
                                            Result = CalcStat("MitMediumPPRat",L,N)
                                        elif SN == 'PHYMITMPRATP':
                                            Result = CalcStat("MitMediumPRatP",L,N)
                                        elif SN == 'PHYMITMPRATPA':
                                            Result = CalcStat("MitMediumPRatPA",L)
                                    else:
                                        Result = CalcStat("MitMediumPRatPB",L)
                                else:
                                    Result = CalcStat("MitMediumPBonus",L)
                            elif SN < 'PHYMITLPBONUS':
                                if SN < 'PHYMITHPBONUS':
                                    if SN > 'PHYMIT':
                                        if SN == 'PHYMITC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("PhyMitCI",CalcStat("PhyMitCILvlFilter",L,N),N),2)
                                        elif SN == 'PHYMITCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPPhyMitC","ItemPntS","MitMediumPRatPB","AdjCreepMit",L,N))
                                        elif SN == 'PHYMITCILVLFILTER':
                                            Result = TranslateValue((0.0,),(565,),N)
                                    elif SN < 'PHYMIT':
                                        if SN == 'PHYMASCI':
                                            Result = CalcStat("MasteryCI",L,N)
                                        elif SN == 'PHYMASOLD':
                                            Result = CalcStat("Mastery",L,N)
                                        elif SN == 'PHYMAST':
                                            Result = CalcStat("MasteryT",L,N)
                                    else:
                                        Result = EquSng(StatLinInter("PntMPPhyMit","ItemPntS","MitMediumPRatPB","AdjItemMit",L,N,2))
                                elif SN > 'PHYMITHPBONUS':
                                    if SN > 'PHYMITHPRATPB':
                                        if SN == 'PHYMITHPRATPC':
                                            Result = CalcStat("MitHeavyPRatPC",L)
                                        elif SN == 'PHYMITHPRATPCAP':
                                            Result = CalcStat("MitHeavyPRatPCap",L)
                                        elif SN == 'PHYMITHPRATPCAPR':
                                            Result = CalcStat("MitHeavyPRatPCapR",L)
                                    elif SN < 'PHYMITHPRATPB':
                                        if SN == 'PHYMITHPPRAT':
                                            Result = CalcStat("MitHeavyPPRat",L,N)
                                        elif SN == 'PHYMITHPRATP':
                                            Result = CalcStat("MitHeavyPRatP",L,N)
                                        elif SN == 'PHYMITHPRATPA':
                                            Result = CalcStat("MitHeavyPRatPA",L)
                                    else:
                                        Result = CalcStat("MitHeavyPRatPB",L)
                                else:
                                    Result = CalcStat("MitHeavyPBonus",L)
                            else:
                                Result = CalcStat("MitLightPBonus",L)
                        else:
                            Result = CalcStat("MasteryC",L,N)
                    elif SN < 'PARTPARRYMITPBONUS':
                        if SN < 'PARTEVADEMITPRATPCAPR':
                            if SN > 'PARTBLOCKPRATPCAP':
                                if SN < 'PARTBPEPRATPCAPR':
                                    if SN > 'PARTBPEPRATPA':
                                        if SN == 'PARTBPEPRATPB':
                                            Result = CalcStat("BRatPartBPE",L)
                                        elif SN == 'PARTBPEPRATPC':
                                            Result = 0.5
                                        elif SN == 'PARTBPEPRATPCAP':
                                            Result = 25.0
                                    elif SN < 'PARTBPEPRATPA':
                                        if SN == 'PARTBLOCKPRATPCAPR':
                                            Result = CalcStat("PartBPEPRatPCapR",L)
                                        elif SN == 'PARTBPEPPRAT':
                                            Result = CalcRatAB(CalcStat("PartBPEPRatPA",L),CalcStat("PartBPEPRatPB",L),CalcStat("PartBPEPRatPCapR",L),N)
                                        elif SN == 'PARTBPEPRATP':
                                            Result = CalcPercAB(CalcStat("PartBPEPRatPA",L),CalcStat("PartBPEPRatPB",L),CalcStat("PartBPEPRatPCap",L),N)
                                    else:
                                        Result = 75.0
                                elif SN > 'PARTBPEPRATPCAPR':
                                    if SN > 'PARTEVADEMITPRATPA':
                                        if SN == 'PARTEVADEMITPRATPB':
                                            Result = CalcStat("PartMitPRatPB",L)
                                        elif SN == 'PARTEVADEMITPRATPC':
                                            Result = CalcStat("PartMitPRatPC",L)
                                        elif SN == 'PARTEVADEMITPRATPCAP':
                                            Result = CalcStat("PartMitPRatPCap",L)
                                    elif SN < 'PARTEVADEMITPRATPA':
                                        if SN == 'PARTEVADEMITPBONUS':
                                            Result = CalcStat("PartMitPBonus",L)
                                        elif SN == 'PARTEVADEMITPPRAT':
                                            Result = CalcStat("PartMitPPRat",L,N)
                                        elif SN == 'PARTEVADEMITPRATP':
                                            Result = CalcStat("PartMitPRatP",L,N)
                                    else:
                                        Result = CalcStat("PartMitPRatPA",L)
                                else:
                                    Result = CalcStat("PartBPEPRatPB",L)*CalcStat("PartBPEPRatPC",L)
                            elif SN < 'PARTBLOCKPRATPCAP':
                                if SN < 'PARTBLOCKMITPRATPCAP':
                                    if SN > 'PARTBLOCKMITPRATP':
                                        if SN == 'PARTBLOCKMITPRATPA':
                                            Result = CalcStat("PartMitPRatPA",L)
                                        elif SN == 'PARTBLOCKMITPRATPB':
                                            Result = CalcStat("PartMitPRatPB",L)
                                        elif SN == 'PARTBLOCKMITPRATPC':
                                            Result = CalcStat("PartMitPRatPC",L)
                                    elif SN < 'PARTBLOCKMITPRATP':
                                        if SN == 'PARTBLOCKMITPBONUS':
                                            Result = CalcStat("PartMitPBonus",L)
                                        elif SN == 'PARTBLOCKMITPPRAT':
                                            Result = CalcStat("PartMitPPRat",L,N)
                                    else:
                                        Result = CalcStat("PartMitPRatP",L,N)
                                elif SN > 'PARTBLOCKMITPRATPCAP':
                                    if SN > 'PARTBLOCKPRATP':
                                        if SN == 'PARTBLOCKPRATPA':
                                            Result = CalcStat("PartBPEPRatPA",L)
                                        elif SN == 'PARTBLOCKPRATPB':
                                            Result = CalcStat("PartBPEPRatPB",L)
                                        elif SN == 'PARTBLOCKPRATPC':
                                            Result = CalcStat("PartBPEPRatPC",L)
                                    elif SN < 'PARTBLOCKPRATP':
                                        if SN == 'PARTBLOCKMITPRATPCAPR':
                                            Result = CalcStat("PartMitPRatPCapR",L)
                                        elif SN == 'PARTBLOCKPBONUS':
                                            Result = CalcStat("PartBPEPBonus",L)
                                        elif SN == 'PARTBLOCKPPRAT':
                                            Result = CalcStat("PartBPEPPRat",L,N)
                                    else:
                                        Result = CalcStat("PartBPEPRatP",L,N)
                                else:
                                    Result = CalcStat("PartMitPRatPCap",L)
                            else:
                                Result = CalcStat("PartBPEPRatPCap",L)
                        elif SN > 'PARTEVADEMITPRATPCAPR':
                            if SN > 'PARTFINESSEDMGPRATPCAPR':
                                if SN < 'PARTMITPBONUS':
                                    if SN > 'PARTFINESSEPRATPB':
                                        if SN == 'PARTFINESSEPRATPC':
                                            Result = 0.5
                                        elif SN == 'PARTFINESSEPRATPCAP':
                                            Result = 50.0
                                        elif SN == 'PARTFINESSEPRATPCAPR':
                                            Result = CalcStat("PartFinessePRatPB",L)*CalcStat("PartFinessePRatPC",L)
                                    elif SN < 'PARTFINESSEPRATPB':
                                        if SN == 'PARTFINESSEPPRAT':
                                            Result = CalcRatAB(CalcStat("PartFinessePRatPA",L),CalcStat("PartFinessePRatPB",L),CalcStat("PartFinessePRatPCapR",L),N)
                                        elif SN == 'PARTFINESSEPRATP':
                                            Result = CalcPercAB(CalcStat("PartFinessePRatPA",L),CalcStat("PartFinessePRatPB",L),CalcStat("PartFinessePRatPCap",L),N)
                                        elif SN == 'PARTFINESSEPRATPA':
                                            Result = 150.0
                                    else:
                                        Result = CalcStat("BRatStandard",L)
                                elif SN > 'PARTMITPBONUS':
                                    if SN > 'PARTMITPRATPB':
                                        if SN == 'PARTMITPRATPC':
                                            Result = 0.5
                                        elif SN == 'PARTMITPRATPCAP':
                                            Result = 35.0
                                        elif SN == 'PARTMITPRATPCAPR':
                                            Result = CalcStat("PartMitPRatPB",L)*CalcStat("PartMitPRatPC",L)
                                    elif SN < 'PARTMITPRATPB':
                                        if SN == 'PARTMITPPRAT':
                                            Result = CalcRatAB(CalcStat("PartMitPRatPA",L),CalcStat("PartMitPRatPB",L),CalcStat("PartMitPRatPCapR",L),N)
                                        elif SN == 'PARTMITPRATP':
                                            Result = CalcPercAB(CalcStat("PartMitPRatPA",L),CalcStat("PartMitPRatPB",L),CalcStat("PartMitPRatPCap",L),N)
                                        elif SN == 'PARTMITPRATPA':
                                            Result = 105.0
                                    else:
                                        Result = CalcStat("BRatPartBPE",L)
                                else:
                                    Result = 0.1
                            elif SN < 'PARTFINESSEDMGPRATPCAPR':
                                if SN < 'PARTEVADEPRATPCAP':
                                    if SN > 'PARTEVADEPRATP':
                                        if SN == 'PARTEVADEPRATPA':
                                            Result = CalcStat("PartBPEPRatPA",L)
                                        elif SN == 'PARTEVADEPRATPB':
                                            Result = CalcStat("PartBPEPRatPB",L)
                                        elif SN == 'PARTEVADEPRATPC':
                                            Result = CalcStat("PartBPEPRatPC",L)
                                    elif SN < 'PARTEVADEPRATP':
                                        if SN == 'PARTEVADEPBONUS':
                                            Result = CalcStat("PartBPEPBonus",L)
                                        elif SN == 'PARTEVADEPPRAT':
                                            Result = CalcStat("PartBPEPPRat",L,N)
                                    else:
                                        Result = CalcStat("PartBPEPRatP",L,N)
                                elif SN > 'PARTEVADEPRATPCAP':
                                    if SN > 'PARTFINESSEDMGPRATPA':
                                        if SN == 'PARTFINESSEDMGPRATPB':
                                            Result = CalcStat("BRatStandard",L)
                                        elif SN == 'PARTFINESSEDMGPRATPC':
                                            Result = 0.5
                                        elif SN == 'PARTFINESSEDMGPRATPCAP':
                                            Result = 50.0
                                    elif SN < 'PARTFINESSEDMGPRATPA':
                                        if SN == 'PARTEVADEPRATPCAPR':
                                            Result = CalcStat("PartBPEPRatPCapR",L)
                                        elif SN == 'PARTFINESSEDMGPPRAT':
                                            Result = CalcRatAB(CalcStat("PartFinesseDmgPRatPA",L),CalcStat("PartFinesseDmgPRatPB",L),CalcStat("PartFinesseDmgPRatPCapR",L),N)
                                        elif SN == 'PARTFINESSEDMGPRATP':
                                            Result = CalcPercAB(CalcStat("PartFinesseDmgPRatPA",L),CalcStat("PartFinesseDmgPRatPB",L),CalcStat("PartFinesseDmgPRatPCap",L),N)
                                    else:
                                        Result = 150.0
                                else:
                                    Result = CalcStat("PartBPEPRatPCap",L)
                            else:
                                Result = CalcStat("PartFinesseDmgPRatPB",L)*CalcStat("PartFinesseDmgPRatPC",L)
                        else:
                            Result = CalcStat("PartMitPRatPCapR",L)
                    else:
                        Result = CalcStat("PartMitPBonus",L)
                else:
                    Result = CalcStat("BPET",L,N)
            else:
                Result = EquSng(StatLinInter("PntMPPhyMit","TraitPntS","MitMediumPRatPB","AdjTraitMit",L,N,2))
        elif SN > 'TACMITMPRATPCAPR':
            if SN > 'WARDENCDWILLTOPHYMIT':
                if SN < 'WORTHTABQ':
                    if SN > 'WORTHTABAY':
                        if SN < 'WORTHTABCA':
                            if SN > 'WORTHTABBL':
                                if SN < 'WORTHTABBT':
                                    if SN > 'WORTHTABBP':
                                        if SN == 'WORTHTABBQ':
                                            if L <= 1:
                                                Result = 50.0
                                            elif L <= 49:
                                                Result = RoundDbl(2.5*L+100.0,0)
                                            else:
                                                Result = 3.0*L+75.0
                                        elif SN == 'WORTHTABBR':
                                            if L <= 49:
                                                Result = CalcStat("WorthTabBQ",L)*2.0
                                            else:
                                                Result = 4.0*L+250.0
                                        elif SN == 'WORTHTABBS':
                                            Result = CalcStat("WorthTabBR",L)*2.0
                                    elif SN < 'WORTHTABBP':
                                        if SN == 'WORTHTABBM':
                                            if L <= 1:
                                                Result = 10.0
                                            else:
                                                Result = 20.0*L-20.0
                                        elif SN == 'WORTHTABBN':
                                            if L <= 1:
                                                Result = 400.0
                                            else:
                                                Result = 20.0*L+800.0
                                        elif SN == 'WORTHTABBO':
                                            if L <= 10:
                                                Result = 10.0
                                            elif L <= 40:
                                                Result = RoundDbl(0.1*L-0.55,0)*50.0-25.0
                                            elif L <= 80:
                                                Result = RoundDbl(0.1*L-0.55,0)*50.0
                                            else:
                                                Result = RoundDbl(0.1*L-0.55,0)*25.0+175.0
                                    else:
                                        if L <= 10:
                                            Result = 156.25*L+1562.5
                                        elif L <= 20:
                                            Result = 312.5*L
                                        elif L <= 30:
                                            Result = 625.0*L-6250.0
                                        elif L <= 40:
                                            Result = 1250.0*L-25000.0
                                        else:
                                            Result = 2500.0*L-75000.0
                                elif SN > 'WORTHTABBT':
                                    if SN > 'WORTHTABBX':
                                        if SN == 'WORTHTABBY':
                                            Result = 90000.0
                                        elif SN == 'WORTHTABBZ':
                                            if L <= 10:
                                                Result = 27.42*L+273.1
                                            elif L <= 20:
                                                Result = 54.69*L
                                            elif L <= 30:
                                                Result = 109.35*L-1093.0
                                            elif L <= 40:
                                                Result = 218.75*L-4375.0
                                            elif L <= 80:
                                                Result = 437.5*L-13125.0
                                            else:
                                                Result = 437.0*L-13085.0
                                        elif SN == 'WORTHTABC':
                                            Result = CalcStat("WorthTabD",L)+20.0
                                    elif SN < 'WORTHTABBX':
                                        if SN == 'WORTHTABBU':
                                            if L <= 80:
                                                Result = 20.0*L+300.0
                                            else:
                                                Result = 10.0*L+1100.0
                                        elif SN == 'WORTHTABBV':
                                            if L <= 29:
                                                Result = 1250.0
                                            else:
                                                Result = RoundDbl(0.05*L-1.0,0)*2500.0
                                        elif SN == 'WORTHTABBW':
                                            if L <= 1:
                                                Result = 645.0
                                            elif L <= 9:
                                                Result = 20.0*L+980.0
                                            else:
                                                Result = 50.0*L+920.0
                                    else:
                                        if L <= 10:
                                            Result = RoundDbl(0.1*L+0.45,0)*3.0
                                        elif L <= 140:
                                            Result = RoundDbl(0.1*L-0.6,0)*6.0
                                        else:
                                            Result = RoundDbl(0.1*L+0.4,0)*4.0+22.0
                                else:
                                    Result = 62500.0
                            elif SN < 'WORTHTABBL':
                                if SN < 'WORTHTABBD':
                                    if SN > 'WORTHTABB':
                                        if SN == 'WORTHTABBA':
                                            Result = 5.0*L+385.0
                                        elif SN == 'WORTHTABBB':
                                            if L <= 1:
                                                Result = 40.0
                                            elif L <= 10:
                                                Result = RoundDbl(0.35*L-0.1,0)*20.0
                                            elif L <= 13:
                                                Result = 100.0
                                            elif L <= 19:
                                                Result = RoundDbl(0.35*L+1.6,0)*20.0
                                            elif L <= 25:
                                                Result = RoundDbl(2.0*L+150.0,-1)
                                            elif L <= 40:
                                                Result = RoundDbl(2.0*L+164.0,-1)
                                            elif L <= 49:
                                                Result = RoundDbl(1.0*L+201.0,-1)
                                            else:
                                                Result = 20.0*L-740.0
                                        elif SN == 'WORTHTABBC':
                                            if L <= 34:
                                                Result = RoundDbl(L/15.0+0.8,0)*3750.0+1250.0
                                            elif L <= 35:
                                                Result = 100000.0
                                            else:
                                                Result = 125500.0
                                    elif SN < 'WORTHTABB':
                                        if SN == 'WORTHTABAZ':
                                            if L <= 10:
                                                Result = CalcStat("WorthTabAZBase",L)*62.5
                                            elif L <= 65:
                                                Result = CalcStat("WorthTabAZBase",L)*125.0
                                            else:
                                                Result = CalcStat("WorthTabAZBase",L)*25.0
                                        elif SN == 'WORTHTABAZBASE':
                                            if L <= 44:
                                                Result = RoundDbl(0.0525*L+0.7,0)
                                            elif L <= 65:
                                                Result = RoundDbl(0.19*L-4.85,0)
                                            elif L <= 81:
                                                Result = RoundDbl(0.19*L+28.15,0)
                                            else:
                                                Result = RoundDbl(0.19*L+28.15+RoundDbl(L*0.05-4.55,0)*0.2,0)
                                    else:
                                        if L <= 50:
                                            Result = 8.25*L+22.25
                                        else:
                                            Result = 8.0*L+35.0
                                elif SN > 'WORTHTABBD':
                                    if SN > 'WORTHTABBH':
                                        if SN == 'WORTHTABBI':
                                            Result = CalcStat("WorthTabG",L)-25.0
                                        elif SN == 'WORTHTABBJ':
                                            Result = RoundDbl(0.1*L+0.45,0)*3.0
                                        elif SN == 'WORTHTABBK':
                                            if L <= 10:
                                                Result = RoundDbl(0.1*L+0.45,0)
                                            else:
                                                Result = RoundDbl(0.1*L-0.6,0)*2.0
                                    elif SN < 'WORTHTABBH':
                                        if SN == 'WORTHTABBE':
                                            if L <= 1:
                                                Result = 60.0
                                            elif L <= 7:
                                                Result = RoundDbl(L/3.0,0)*40.0+30.0
                                            elif L <= 13:
                                                Result = RoundDbl(L/3.0,0)*130.0-210.0
                                            elif L <= 19:
                                                Result = RoundDbl(L/3.0,0)*60.0+140.0
                                            elif L <= 25:
                                                Result = RoundDbl(L/3.0,0)*10.0+480.0
                                            elif L <= 46:
                                                Result = RoundDbl(L/3.0,0)*10.0+490.0
                                            elif L <= 50:
                                                Result = 660.0
                                            else:
                                                Result = 20.0*L-320.0
                                        elif SN == 'WORTHTABBF':
                                            Result = CalcStat("WorthTabAV",L)+20.0
                                        elif SN == 'WORTHTABBG':
                                            if L <= 7:
                                                Result = RoundDbl(0.2*L-0.4,0)*2.0+1.0
                                            elif L <= 16:
                                                Result = RoundDbl(L/3.0-2.0,0)*6.0
                                            elif L <= 22:
                                                Result = RoundDbl(L/3.0+1.0,0)*3.0
                                            elif L <= 25:
                                                Result = RoundDbl(L/3.0+1.0,0)*3.0-2.0
                                            elif L <= 80:
                                                Result = RoundDbl(L/3.0+18.0,0)-2.0
                                            else:
                                                Result = 1.0*L-37.0
                                    else:
                                        if L <= 80:
                                            Result = RoundDbl(0.05*L-0.05,0)+RoundDbl(0.05*L+0.45,0)
                                        else:
                                            Result = RoundDbl(0.05*L-0.1,0)+RoundDbl(0.05*L+0.45,0)
                                else:
                                    Result = CalcStat("WorthTabK",L)+1.0
                            else:
                                if L <= 35:
                                    Result = 126600.0
                                elif L <= 46:
                                    Result = 150600.0
                                elif L <= 47:
                                    Result = 180720.0
                                else:
                                    Result = 150600.0
                        elif SN > 'WORTHTABCA':
                            if SN > 'WORTHTABCQ':
                                if SN < 'WORTHTABI':
                                    if SN > 'WORTHTABE':
                                        if SN == 'WORTHTABF':
                                            Result = 0.1
                                        elif SN == 'WORTHTABG':
                                            if L <= 1:
                                                Result = 50.0
                                            else:
                                                Result = CalcStat("WorthTabAF",L)+100.0
                                        elif SN == 'WORTHTABH':
                                            if L <= 2:
                                                Result = 1.0*L
                                            elif L <= 9:
                                                Result = 1.48*L-2.85
                                            elif L <= 11:
                                                Result = 2.5*L-13.0
                                            elif L <= 24:
                                                Result = 2.5*L-10.0
                                            else:
                                                Result = 5*L-70.0
                                    elif SN < 'WORTHTABE':
                                        if SN == 'WORTHTABCR':
                                            Result = CalcStat("WorthTabM",L)-15.0
                                        elif SN == 'WORTHTABCS':
                                            Result = CalcStat("WorthTabBR",L)*3.0
                                        elif SN == 'WORTHTABD':
                                            if L <= 49:
                                                Result = 7.5*L
                                            else:
                                                Result = 8.0*L-25.0
                                    else:
                                        if L <= 9:
                                            Result = 30.0*L+50.0
                                        else:
                                            Result = 7.0*L+280.0
                                elif SN > 'WORTHTABI':
                                    if SN > 'WORTHTABM':
                                        if SN == 'WORTHTABN':
                                            Result = CalcStat("WorthTabAF",L)+25.0
                                        elif SN == 'WORTHTABO':
                                            Result = CalcStat("WorthTabB",L)+11.0
                                        elif SN == 'WORTHTABP':
                                            Result = CalcStat("WorthTabE",L)
                                    elif SN < 'WORTHTABM':
                                        if SN == 'WORTHTABJ':
                                            if L <= 4:
                                                Result = 2.5*L+7.5
                                            elif L <= 5:
                                                Result = 23.0
                                            else:
                                                Result = 4.0*L
                                        elif SN == 'WORTHTABK':
                                            if L <= 9:
                                                Result = 12.0*L+24.0
                                            else:
                                                Result = 7.0*L+74.0
                                        elif SN == 'WORTHTABL':
                                            Result = CalcStat("WorthTabB",L)+19.25
                                    else:
                                        if L <= 9:
                                            Result = 10.0*L+11.0
                                        elif L <= 49:
                                            Result = 4.0*L+65.0
                                        else:
                                            Result = 5.0*L+15.0
                                else:
                                    if L <= 4:
                                        Result = 1.0
                                    elif L <= 10:
                                        Result = 0.7*L-1.0
                                    elif L <= 15:
                                        Result = 1.4*L-7.0
                                    elif L <= 24:
                                        Result = 1.25*L-5.0
                                    elif L <= 49:
                                        Result = 2.5*L-35.0
                                    else:
                                        Result = 3.0*L-60.0
                            elif SN < 'WORTHTABCQ':
                                if SN < 'WORTHTABCI':
                                    if SN > 'WORTHTABCE':
                                        if SN == 'WORTHTABCF':
                                            if L <= 20:
                                                Result = RoundDbl(0.1*L-0.55,0)*600.0+200.0
                                            elif L <= 40:
                                                Result = RoundDbl(0.1*L-0.55,0)*1000.0-500.0
                                            elif L <= 60:
                                                Result = RoundDbl(0.1*L-0.55,0)*2000.0-4000.0
                                            elif L <= 70:
                                                Result = 8500.0
                                            elif L <= 140:
                                                Result = RoundDbl(0.1*L-0.55,0)*2500.0-7500.0
                                            elif L <= 200:
                                                Result = RoundDbl(0.1*L-0.55,0)*3000.0-14000.0
                                            else:
                                                Result = RoundDbl(0.1*L-0.55,0)*2500.0-3500.0
                                        elif SN == 'WORTHTABCG':
                                            Result = 20.0
                                        elif SN == 'WORTHTABCH':
                                            Result = 50000.0
                                    elif SN < 'WORTHTABCE':
                                        if SN == 'WORTHTABCB':
                                            Result = 0.1
                                        elif SN == 'WORTHTABCC':
                                            Result = CalcStat("WorthTabBK",L)*5.0
                                        elif SN == 'WORTHTABCD':
                                            Result = CalcStat("WorthTabBK",L)*25.0
                                    else:
                                        Result = CalcStat("WorthTabBN",L)*10.0
                                elif SN > 'WORTHTABCI':
                                    if SN > 'WORTHTABCM':
                                        if SN == 'WORTHTABCN':
                                            Result = RoundDbl(0.1*L+0.5,0)*10000.0
                                        elif SN == 'WORTHTABCO':
                                            Result = CalcStat("WorthTabAB",L)
                                        elif SN == 'WORTHTABCP':
                                            Result = 1.0
                                    elif SN < 'WORTHTABCM':
                                        if SN == 'WORTHTABCJ':
                                            Result = 20000.0
                                        elif SN == 'WORTHTABCK':
                                            Result = 15000.0
                                        elif SN == 'WORTHTABCL':
                                            Result = 12500.0
                                    else:
                                        Result = 7500.0
                                else:
                                    Result = 40000.0
                            else:
                                if L <= 10:
                                    Result = RoundDbl(0.3*L+0.2,0)*2.0
                                elif L <= 16:
                                    Result = RoundDbl(0.25*L-1.0,0)*6.0
                                elif L <= 22:
                                    Result = RoundDbl(0.3*L+5.5,0)*2.0
                                elif L <= 50:
                                    Result = RoundDbl((1.0/6.0)*L+8.75,0)*2.0
                                elif L <= 80:
                                    Result = RoundDbl((1.0/3.0)*L-11.5,0)*6.0
                                else:
                                    Result = RoundDbl(0.25*L-4.6,0)*6.0
                        else:
                            if L <= 10:
                                Result = 7.25*L+72.25
                            elif L <= 20:
                                Result = 14.49*L+0.11
                            elif L <= 30:
                                Result = 29.0*L-290.0
                            elif L <= 35:
                                Result = 57.99*L-1160.16
                            elif L <= 40:
                                Result = 57.99*L-1160.12
                            elif L <= 80:
                                Result = 115.94*L-3478.2
                            else:
                                Result = 116.0*L-3483.0
                    elif SN < 'WORTHTABAY':
                        if SN < 'WORTHMPH':
                            if SN > 'WESTERNESSEMIT':
                                if SN < 'WORTHEXT8LIN':
                                    if SN > 'WILLCI':
                                        if SN == 'WILLT':
                                            Result = CalcStat("MainT",L,N)
                                        elif SN == 'WORTHEXT':
                                            if L <= 360:
                                                Result = RoundDbl(CalcStat("StatC",L,C),0)
                                            elif L <= 601:
                                                Result = RoundDbl(CalcStat("StatC",L-1,C),0)
                                        elif SN == 'WORTHEXT4LIN':
                                            if L <= 501:
                                                Result = CalcStat("WorthExt",L,C)
                                            elif L <= 601:
                                                Result = CalcStat("WorthExt",501,C)+(L-501)*4.0
                                    elif SN < 'WILLCI':
                                        if SN == 'WESTERNESSEMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                        elif SN == 'WILL':
                                            Result = CalcStat("Main",L,N)
                                        elif SN == 'WILLC':
                                            Result = CalcStat("MainC",L,N)
                                    else:
                                        Result = CalcStat("MainCI",L,N)
                                elif SN > 'WORTHEXT8LIN':
                                    if SN > 'WORTHMPD':
                                        if SN == 'WORTHMPE':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((1.0,1.1,1.15,1.2,1.25),L))
                                        elif SN == 'WORTHMPF':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((0.5,1.0,1.25,1.5,2.0),L))
                                        elif SN == 'WORTHMPG':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((1.0,2.0,3.0,4.0,5.0),L))
                                    elif SN < 'WORTHMPD':
                                        if SN == 'WORTHMPA':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((1.0,1.1,1.15,1.2,1.3),L))
                                        elif SN == 'WORTHMPB':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((1.0,1.2,2.0,3.0,4.0),L))
                                        elif SN == 'WORTHMPC':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((1.0,1.0,1.0,1.0,1.0),L))
                                    else:
                                        if 1 <= L <= 5:
                                            Result = EquSng(DataTableValue((1.0,1.0,1.0,2.0,3.0),L))
                                else:
                                    if L <= 501:
                                        Result = CalcStat("WorthExt",L,C)
                                    elif L <= 601:
                                        Result = CalcStat("WorthExt",501,C)+(L-501)*8.0
                            elif SN < 'WESTERNESSEMIT':
                                if SN < 'WARLEADERCDCALCTYPENONPHYMIT':
                                    if SN > 'WARDINGLOREPHYMIT':
                                        if SN == 'WARDINGLORETACMIT':
                                            if L <= 105:
                                                Result = CalcStat("Mitigation",L,1.6)
                                            elif L == 120 or L == 130:
                                                Result = CalcStat("TacMitT",L,1.6)
                                            else:
                                                Result = CalcStat("TacMitT",L,1.2)
                                        elif SN == 'WARLEADERCANBLOCK':
                                            Result = 1
                                        elif SN == 'WARLEADERCDCALCTYPECOMPHYMIT':
                                            Result = 14
                                    elif SN < 'WARDINGLOREPHYMIT':
                                        if SN == 'WARDENCDWILLTORESIST':
                                            Result = 1.0
                                        elif SN == 'WARDENCDWILLTOTACMIT':
                                            Result = 1.5
                                    else:
                                        if L <= 105:
                                            Result = CalcStat("Mitigation",L,1.6)
                                        elif L == 120 or L == 130:
                                            Result = CalcStat("PhyMitT",L,1.6)
                                        else:
                                            Result = CalcStat("PhyMitT",L,1.2)
                                elif SN > 'WARLEADERCDCALCTYPENONPHYMIT':
                                    if SN > 'WEAVERCDCALCTYPECOMPHYMIT':
                                        if SN == 'WEAVERCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'WEAVERCDCALCTYPETACMIT':
                                            Result = 27
                                        elif SN == 'WEAVERCDHASPOWER':
                                            Result = 1
                                    elif SN < 'WEAVERCDCALCTYPECOMPHYMIT':
                                        if SN == 'WARLEADERCDCALCTYPETACMIT':
                                            Result = 27
                                        elif SN == 'WARLEADERCDHASPOWER':
                                            Result = 1
                                        elif SN == 'WEAVERCANBLOCK':
                                            Result = 1
                                    else:
                                        Result = 13
                                else:
                                    Result = 14
                            else:
                                Result = CalcStat("DmgTypeMit",L,N)
                        elif SN > 'WORTHMPH':
                            if SN > 'WORTHTABAJ':
                                if SN < 'WORTHTABAQ':
                                    if SN > 'WORTHTABAM':
                                        if SN == 'WORTHTABAN':
                                            if L <= 50:
                                                Result = 8.25*L+27.75
                                            else:
                                                Result = 8.0*L+40.0
                                        elif SN == 'WORTHTABAO':
                                            Result = CalcStat("WorthTabE",L)
                                        elif SN == 'WORTHTABAP':
                                            Result = CalcStat("WorthTabAQ",L)
                                    elif SN < 'WORTHTABAM':
                                        if SN == 'WORTHTABAK':
                                            if L <= 49:
                                                Result = CalcStat("WorthTabALBase",L+1)
                                            else:
                                                Result = 9.0*L+78.0
                                        elif SN == 'WORTHTABAL':
                                            if L <= 49:
                                                Result = CalcStat("WorthTabALBase",L)
                                            else:
                                                Result = 9.0*L+69.0
                                        elif SN == 'WORTHTABALBASE':
                                            Result = 9.86*L+23.51+RoundDbl(L*0.1+0.3,0)*0.4
                                    else:
                                        Result = CalcStat("WorthTabB",L)
                                elif SN > 'WORTHTABAQ':
                                    if SN > 'WORTHTABAU':
                                        if SN == 'WORTHTABAV':
                                            if L <= 4:
                                                Result = RoundDbl(3.0*L+20.0,-1)
                                            elif L <= 7:
                                                Result = 70.0
                                            elif L <= 10:
                                                Result = 140.0
                                            elif L <= 13:
                                                Result = 270.0
                                            elif L <= 16:
                                                Result = 400.0
                                            elif L <= 19:
                                                Result = 460.0
                                            elif L <= 25:
                                                Result = RoundDbl(3.0*L+447.5,-1)
                                            elif L <= 46:
                                                Result = RoundDbl(3.2*L+455.0,-1)
                                            elif L <= 50:
                                                Result = 620.0
                                            else:
                                                Result = 20.0*L-360.0
                                        elif SN == 'WORTHTABAW':
                                            if L <= 1:
                                                Result = 50.0
                                            elif L <= 49:
                                                Result = 2.5*L+102.5
                                            elif L <= 80:
                                                Result = 3.0*L+78.0
                                            elif L <= 120:
                                                Result = 2.97*L+79.5
                                            else:
                                                Result = 3.0*L+75.0
                                        elif SN == 'WORTHTABAX':
                                            if L <= 16:
                                                Result = 10.75*L+54.0
                                            elif L <= 34:
                                                Result = 10.75*L+53.7
                                            elif L <= 35:
                                                Result = 429.0
                                            elif L <= 41:
                                                Result = 10.65*L+57.1
                                            elif L <= 49:
                                                Result = 10.68*L+56.25
                                            else:
                                                Result = 12.0*L-9.0
                                    elif SN < 'WORTHTABAU':
                                        if SN == 'WORTHTABAR':
                                            Result = CalcStat("WorthTabD",L)+37.5
                                        elif SN == 'WORTHTABAS':
                                            Result = CalcStat("WorthTabU",L)
                                        elif SN == 'WORTHTABAT':
                                            if L <= 4:
                                                Result = RoundDbl(3.0*L+20.0,-1)
                                            elif L <= 7:
                                                Result = 60.0
                                            elif L <= 10:
                                                Result = 100.0
                                            elif L <= 13:
                                                Result = 180.0
                                            elif L <= 16:
                                                Result = 270.0
                                            elif L <= 19:
                                                Result = 310.0
                                            elif L <= 40:
                                                Result = RoundDbl(3.2*L+274.0,-1)
                                            elif L <= 43:
                                                Result = 400.0
                                            elif L <= 53:
                                                Result = RoundDbl(1.9*L+334.0,-1)
                                            elif L <= 56:
                                                Result = 460.0
                                            elif L <= 59:
                                                Result = 480.0
                                            else:
                                                Result = 20.0*L-680.0
                                    else:
                                        Result = CalcStat("WorthTabBN",L)*1.25
                                else:
                                    if L <= 10:
                                        Result = 7.5*L+60.0
                                    elif L <= 49:
                                        Result = 5.5*L+80.0
                                    else:
                                        Result = 6.0*L+55.0
                            elif SN < 'WORTHTABAJ':
                                if SN < 'WORTHTABAB':
                                    if SN > 'WORTHMPK':
                                        if SN == 'WORTHMPL':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((2.0,2.0,2.0,2.0,2.0),L))
                                        elif SN == 'WORTHTABA':
                                            if L <= 1:
                                                Result = 1.0
                                            else:
                                                Result = CalcStat("WorthTabAF",L)
                                        elif SN == 'WORTHTABAA':
                                            Result = CalcStat("WorthTabD",L)+20.0
                                    elif SN < 'WORTHMPK':
                                        if SN == 'WORTHMPI':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((1.0,2.0,2.5,3.0,10.0),L))
                                        elif SN == 'WORTHMPJ':
                                            if 1 <= L <= 5:
                                                Result = EquSng(DataTableValue((1.0,1.0,1.0,1.0,5.0),L))
                                    else:
                                        if 1 <= L <= 5:
                                            Result = EquSng(DataTableValue((1.0,1.2,1.3,1.35,1.4),L))
                                elif SN > 'WORTHTABAB':
                                    if SN > 'WORTHTABAF':
                                        if SN == 'WORTHTABAG':
                                            Result = CalcStat("WorthTabAF",L)+25.0
                                        elif SN == 'WORTHTABAH':
                                            if L <= 49:
                                                Result = CalcStat("WorthTabALBase",L+7)-66.0
                                            else:
                                                Result = 9.0*L+72.0
                                        elif SN == 'WORTHTABAI':
                                            if L <= 16:
                                                Result = 10.73*L+54.3
                                            elif L <= 34:
                                                Result = 10.735*L+54.0
                                            elif L <= 35:
                                                Result = 429.0
                                            elif L <= 41:
                                                Result = 10.65*L+57.1
                                            elif L <= 49:
                                                Result = 10.7*L+55.3
                                            else:
                                                Result = 9.0*L+141.0
                                    elif SN < 'WORTHTABAF':
                                        if SN == 'WORTHTABAC':
                                            Result = CalcStat("WorthTabE",L)-30.0
                                        elif SN == 'WORTHTABAD':
                                            Result = 7.0*L+100.0
                                        elif SN == 'WORTHTABAE':
                                            Result = CalcStat("WorthTabE",L)
                                    else:
                                        if L <= 49:
                                            Result = 2.5*L
                                        else:
                                            Result = 3.0*L-25.0
                                else:
                                    Result = 7.0*L+50.0
                            else:
                                Result = CalcStat("WorthTabAH",L)
                        else:
                            if 1 <= L <= 5:
                                Result = EquSng(DataTableValue((1.0,1.2,1.8,3.2,5.0),L))
                    else:
                        Result = 5.0*L
                elif SN > 'WORTHTABQ':
                    if SN > 'WORTHVALBY':
                        if SN < 'WORTHVALM':
                            if SN > 'WORTHVALCM':
                                if SN < 'WORTHVALE':
                                    if SN > 'WORTHVALCQ':
                                        if SN == 'WORTHVALCR':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCR"))
                                        elif SN == 'WORTHVALCS':
                                            Result = EquSng(CalcStat("WorthMpE",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCS"))
                                        elif SN == 'WORTHVALD':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabD"))
                                    elif SN < 'WORTHVALCQ':
                                        if SN == 'WORTHVALCN':
                                            Result = EquSng(CalcStat("WorthMpI",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCN"))
                                        elif SN == 'WORTHVALCO':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCO"))
                                        elif SN == 'WORTHVALCP':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCP"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpK",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCQ"))
                                elif SN > 'WORTHVALE':
                                    if SN > 'WORTHVALI':
                                        if SN == 'WORTHVALJ':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabJ"))
                                        elif SN == 'WORTHVALK':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabK"))
                                        elif SN == 'WORTHVALL':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabL"))
                                    elif SN < 'WORTHVALI':
                                        if SN == 'WORTHVALF':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthTabF",L))
                                        elif SN == 'WORTHVALG':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabG"))
                                        elif SN == 'WORTHVALH':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabH"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabI"))
                                else:
                                    Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabE"))
                            elif SN < 'WORTHVALCM':
                                if SN < 'WORTHVALCE':
                                    if SN > 'WORTHVALCA':
                                        if SN == 'WORTHVALCB':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthTabCB",L))
                                        elif SN == 'WORTHVALCC':
                                            Result = EquSng(CalcStat("WorthMpL",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabCC"))
                                        elif SN == 'WORTHVALCD':
                                            Result = EquSng(CalcStat("WorthMpL",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabCD"))
                                    elif SN < 'WORTHVALCA':
                                        if SN == 'WORTHVALBZ':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBZ"))
                                        elif SN == 'WORTHVALC':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabC"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCA"))
                                elif SN > 'WORTHVALCE':
                                    if SN > 'WORTHVALCI':
                                        if SN == 'WORTHVALCJ':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCJ"))
                                        elif SN == 'WORTHVALCK':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCK"))
                                        elif SN == 'WORTHVALCL':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCL"))
                                    elif SN < 'WORTHVALCI':
                                        if SN == 'WORTHVALCF':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabCF"))
                                        elif SN == 'WORTHVALCG':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCG"))
                                        elif SN == 'WORTHVALCH':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCH"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCI"))
                                else:
                                    Result = EquSng(CalcStat("WorthMpH",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCE"))
                            else:
                                Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabCM"))
                        elif SN > 'WORTHVALM':
                            if SN > 'WPNDMGMAX':
                                if SN < 'WRDFINESSE':
                                    if SN > 'WPNDPSQTYMP':
                                        if SN == 'WPNDPSVARIANCETYPE':
                                            if 1 <= L <= 3:
                                                Result = EquSng(DataTableValue((0.25,0.25,0.25),L))
                                        elif SN == 'WRDBATSTRIKESCRITDEF':
                                            Result = -CalcStat("CritDefT",L,CalcStat("Trait123Choice",N)*0.4)
                                        elif SN == 'WRDCRITDEF':
                                            Result = CalcStat("CritDefT",L,1.0)
                                    elif SN < 'WPNDPSQTYMP':
                                        if SN == 'WPNDMGMIN':
                                            Result = EquSng(((2.0-2.0*CalcStat("WpnDPSVarianceType",EnumIndex(C,2,"OTB")))/(2.0-CalcStat("WpnDPSVarianceType",EnumIndex(C,2,"OTB"))))*CalcStat("WpnDPS",L,C))
                                        elif SN == 'WPNDPS':
                                            Result = EquSng(CalcStat("CombatBasePhyDPS",L,CalcStat("WpnDPSCatMP",EnumIndex(C,1,"HLNSV")*4+EnumIndex(C,2,"OTB")))*CalcStat("WpnDPSQtyMP",EnumIndex(C,3,"WYPTG")))
                                        elif SN == 'WPNDPSCATMP':
                                            if 1 <= L <= 23:
                                                Result = DataTableValue((1.0,1.0,1.0,1.0,1.0,1.4,1.4,1.0,0.9,1.2,1.2,1.0,1.0,1.4,1.4,1.0,0.8,0.8,0.8,1.0,0.9,1.2,1.2),L)
                                    else:
                                        if 1 <= L <= 5:
                                            Result = EquSng(DataTableValue((1.0,1.02,1.04,1.08,1.12),L))
                                elif SN > 'WRDFINESSE':
                                    if SN > 'WRDSHIELDMASBLOCK':
                                        if SN == 'WRDSHIELDTACTCRITDEF':
                                            Result = CalcStat("CritDefT",L,2.0)
                                        elif SN == 'WRDSTDYOURGRBLOCK':
                                            Result = CalcStat("BlockT",L,CalcStat("Trait1234Choice",N)*0.4)
                                        elif SN == 'WRDSTDYOURGRPARRY':
                                            Result = CalcStat("ParryT",L,CalcStat("Trait1234Choice",N)*0.4)
                                    elif SN < 'WRDSHIELDMASBLOCK':
                                        if SN == 'WRDIMPRBLADESPARRY':
                                            Result = CalcStat("ParryT",L,2.8)
                                        elif SN == 'WRDPHYMAS':
                                            Result = CalcStat("PhyMasT",L,CalcStat("Trait123455Choice",N)*0.4)
                                        elif SN == 'WRDRECKLESSNCRITHIT':
                                            Result = CalcStat("CritHitT",L,2.4)
                                    else:
                                        Result = CalcStat("BlockT",L,2.8)
                                else:
                                    Result = CalcStat("FinesseT",L,CalcStat("Trait12345Choice",N)*0.4)
                            elif SN < 'WPNDMGMAX':
                                if SN < 'WORTHVALU':
                                    if SN > 'WORTHVALQ':
                                        if SN == 'WORTHVALR':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabR"))
                                        elif SN == 'WORTHVALS':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabS"))
                                        elif SN == 'WORTHVALT':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt8Lin",L,"WorthTabT"))
                                    elif SN < 'WORTHVALQ':
                                        if SN == 'WORTHVALN':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabN"))
                                        elif SN == 'WORTHVALO':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabO"))
                                        elif SN == 'WORTHVALP':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabP"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabQ"))
                                elif SN > 'WORTHVALU':
                                    if SN > 'WORTHVALY':
                                        if SN == 'WORTHVALZ':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabZ"))
                                        elif SN == 'WOUNDRESIST':
                                            Result = CalcStat("ResistAdd",L,N)
                                        elif SN == 'WOUNDRESISTT':
                                            Result = CalcStat("ResistAddT",L,N)
                                    elif SN < 'WORTHVALY':
                                        if SN == 'WORTHVALV':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabV"))
                                        elif SN == 'WORTHVALW':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabW"))
                                        elif SN == 'WORTHVALX':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabX"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabY"))
                                else:
                                    Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabU"))
                            else:
                                Result = EquSng((2.0/(2.0-CalcStat("WpnDPSVarianceType",EnumIndex(C,2,"OTB"))))*CalcStat("WpnDPS",L,C))
                        else:
                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabM"))
                    elif SN < 'WORTHVALBY':
                        if SN < 'WORTHVALAU':
                            if SN > 'WORTHVALAE':
                                if SN < 'WORTHVALAM':
                                    if SN > 'WORTHVALAI':
                                        if SN == 'WORTHVALAJ':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt8Lin",L,"WorthTabAJ"))
                                        elif SN == 'WORTHVALAK':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt8Lin",L,"WorthTabAK"))
                                        elif SN == 'WORTHVALAL':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt8Lin",L,"WorthTabAL"))
                                    elif SN < 'WORTHVALAI':
                                        if SN == 'WORTHVALAF':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAF"))
                                        elif SN == 'WORTHVALAG':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAG"))
                                        elif SN == 'WORTHVALAH':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt8Lin",L,"WorthTabAH"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt8Lin",L,"WorthTabAI"))
                                elif SN > 'WORTHVALAM':
                                    if SN > 'WORTHVALAQ':
                                        if SN == 'WORTHVALAR':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAR"))
                                        elif SN == 'WORTHVALAS':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAS"))
                                        elif SN == 'WORTHVALAT':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAT"))
                                    elif SN < 'WORTHVALAQ':
                                        if SN == 'WORTHVALAN':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAN"))
                                        elif SN == 'WORTHVALAO':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAO"))
                                        elif SN == 'WORTHVALAP':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAP"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAQ"))
                                else:
                                    Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAM"))
                            elif SN < 'WORTHVALAE':
                                if SN < 'WORTHTABX':
                                    if SN > 'WORTHTABT':
                                        if SN == 'WORTHTABU':
                                            if L <= 10:
                                                Result = 9.0*L+20.0
                                            elif L <= 49:
                                                Result = 5.5*L+55.0
                                            else:
                                                Result = 6.0*L+30.0
                                        elif SN == 'WORTHTABV':
                                            Result = CalcStat("WorthTabB",L)-2.75
                                        elif SN == 'WORTHTABW':
                                            Result = CalcStat("WorthTabD",L)+25.0
                                    elif SN < 'WORTHTABT':
                                        if SN == 'WORTHTABR':
                                            if L <= 9:
                                                Result = 12.0*L+30.0
                                            else:
                                                Result = 7.0*L+75.0
                                        elif SN == 'WORTHTABS':
                                            Result = CalcStat("WorthTabD",L)+17.5
                                    else:
                                        if L <= 1:
                                            Result = 54.0
                                        elif L <= 17:
                                            Result = 10.73*L+43.57
                                        elif L <= 35:
                                            Result = 10.735*L+43.265
                                        elif L <= 36:
                                            Result = 429.0
                                        elif L <= 42:
                                            Result = 10.65*L+46.45
                                        elif L <= 49:
                                            Result = 10.7*L+44.6
                                        else:
                                            Result = 9.0*L+130.0
                                elif SN > 'WORTHTABX':
                                    if SN > 'WORTHVALAA':
                                        if SN == 'WORTHVALAB':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAB"))
                                        elif SN == 'WORTHVALAC':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAC"))
                                        elif SN == 'WORTHVALAD':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAD"))
                                    elif SN < 'WORTHVALAA':
                                        if SN == 'WORTHTABY':
                                            Result = CalcStat("WorthTabD",L)+30.0
                                        elif SN == 'WORTHTABZ':
                                            Result = CalcStat("WorthTabR",L)-15.0
                                        elif SN == 'WORTHVALA':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabA"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAA"))
                                else:
                                    Result = CalcStat("WorthTabAF",L)+75.0
                            else:
                                Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAE"))
                        elif SN > 'WORTHVALAU':
                            if SN > 'WORTHVALBI':
                                if SN < 'WORTHVALBQ':
                                    if SN > 'WORTHVALBM':
                                        if SN == 'WORTHVALBN':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBN"))
                                        elif SN == 'WORTHVALBO':
                                            Result = EquSng(CalcStat("WorthMpG",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBO"))
                                        elif SN == 'WORTHVALBP':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBP"))
                                    elif SN < 'WORTHVALBM':
                                        if SN == 'WORTHVALBJ':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBJ"))
                                        elif SN == 'WORTHVALBK':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBK"))
                                        elif SN == 'WORTHVALBL':
                                            Result = EquSng(CalcStat("WorthMpE",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBL"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBM"))
                                elif SN > 'WORTHVALBQ':
                                    if SN > 'WORTHVALBU':
                                        if SN == 'WORTHVALBV':
                                            Result = EquSng(CalcStat("WorthMpD",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBV"))
                                        elif SN == 'WORTHVALBW':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBW"))
                                        elif SN == 'WORTHVALBX':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBX"))
                                    elif SN < 'WORTHVALBU':
                                        if SN == 'WORTHVALBR':
                                            Result = EquSng(CalcStat("WorthMpE",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBR"))
                                        elif SN == 'WORTHVALBS':
                                            Result = EquSng(CalcStat("WorthMpE",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBS"))
                                        elif SN == 'WORTHVALBT':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBT"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpF",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBU"))
                                else:
                                    Result = EquSng(CalcStat("WorthMpE",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBQ"))
                            elif SN < 'WORTHVALBI':
                                if SN < 'WORTHVALBA':
                                    if SN > 'WORTHVALAX':
                                        if SN == 'WORTHVALAY':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabAY"))
                                        elif SN == 'WORTHVALAZ':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabAZ"))
                                        elif SN == 'WORTHVALB':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabB"))
                                    elif SN < 'WORTHVALAX':
                                        if SN == 'WORTHVALAV':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAV"))
                                        elif SN == 'WORTHVALAW':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAW"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAX"))
                                elif SN > 'WORTHVALBA':
                                    if SN > 'WORTHVALBE':
                                        if SN == 'WORTHVALBF':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBF"))
                                        elif SN == 'WORTHVALBG':
                                            Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBG"))
                                        elif SN == 'WORTHVALBH':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBH"))
                                    elif SN < 'WORTHVALBE':
                                        if SN == 'WORTHVALBB':
                                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBB"))
                                        elif SN == 'WORTHVALBC':
                                            Result = EquSng(CalcStat("WorthMpE",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBC"))
                                        elif SN == 'WORTHVALBD':
                                            Result = EquSng(CalcStat("WorthMpB",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBD"))
                                    else:
                                        Result = EquSng(CalcStat("WorthMpJ",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBE"))
                                else:
                                    Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt4Lin",L,"WorthTabBA"))
                            else:
                                Result = EquSng(CalcStat("WorthMpA",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBI"))
                        else:
                            Result = EquSng(CalcStat("WorthMpC",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabAU"))
                    else:
                        Result = EquSng(CalcStat("WorthMpE",EnumIndex(C,1,"WYPTG"))*CalcStat("WorthExt",L,"WorthTabBY"))
                else:
                    Result = 7.0*L+25.0
            elif SN < 'WARDENCDWILLTOPHYMIT':
                if SN < 'VIRTZEALPHYMAS':
                    if SN > 'VIRTFIDELITYVITALITY':
                        if SN < 'VIRTMERCYEVADE':
                            if SN > 'VIRTIDEALISMFATE':
                                if SN < 'VIRTJUSTICEICMR':
                                    if SN > 'VIRTINNOCENCEPHYMIT':
                                        if SN == 'VIRTINNOCENCERESIST':
                                            Result = CalcStat("VSResistM",L)
                                        elif SN == 'VIRTINNOCENCETACMIT':
                                            Result = CalcStat("VSTacMitL",L)
                                        elif SN == 'VIRTINNOCENCEVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    elif SN < 'VIRTINNOCENCEPHYMIT':
                                        if SN == 'VIRTIDEALISMINHEAL':
                                            Result = CalcStat("VSInHealM",L)
                                        elif SN == 'VIRTIDEALISMMORALE':
                                            Result = CalcStat("VSMoraleL",L)
                                        elif SN == 'VIRTIDEALISMVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    else:
                                        Result = CalcStat("VSPhyMitH",L)
                                elif SN > 'VIRTJUSTICEICMR':
                                    if SN > 'VIRTLOYALTYARMOUR':
                                        if SN == 'VIRTLOYALTYINHEAL':
                                            Result = CalcStat("VSInHealL",L)
                                        elif SN == 'VIRTLOYALTYVITALITY':
                                            Result = CalcStat("VSVitalityH",L)
                                        elif SN == 'VIRTLOYALTYVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    elif SN < 'VIRTLOYALTYARMOUR':
                                        if SN == 'VIRTJUSTICEMORALE':
                                            Result = CalcStat("VSMoraleM",L)
                                        elif SN == 'VIRTJUSTICETACMIT':
                                            Result = CalcStat("VSTacMitL",L)
                                        elif SN == 'VIRTJUSTICEVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    else:
                                        Result = CalcStat("VSArmourM",L)
                                else:
                                    Result = CalcStat("VSICMRH",L)
                            elif SN < 'VIRTIDEALISMFATE':
                                if SN < 'VIRTHONESTYTACMAS':
                                    if SN > 'VIRTFORTITUDEMORALE':
                                        if SN == 'VIRTFORTITUDERESIST':
                                            Result = CalcStat("VSResistL",L)
                                        elif SN == 'VIRTFORTITUDEVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                        elif SN == 'VIRTHONESTYCRITHIT':
                                            Result = CalcStat("VSCritHitL",L)
                                    elif SN < 'VIRTFORTITUDEMORALE':
                                        if SN == 'VIRTFIDELITYVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                        elif SN == 'VIRTFORTITUDECRITDEF':
                                            Result = CalcStat("VSCritDefM",L)
                                    else:
                                        Result = CalcStat("VSMoraleH",L)
                                elif SN > 'VIRTHONESTYTACMAS':
                                    if SN > 'VIRTHONOURCRITDEF':
                                        if SN == 'VIRTHONOURMORALE':
                                            Result = CalcStat("VSMoraleH",L)
                                        elif SN == 'VIRTHONOURTACMIT':
                                            Result = CalcStat("VSTacMitM",L)
                                        elif SN == 'VIRTHONOURVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    elif SN < 'VIRTHONOURCRITDEF':
                                        if SN == 'VIRTHONESTYVPPHYMAS':
                                            Result = CalcStat("VSVPPhyMas",L)
                                        elif SN == 'VIRTHONESTYVPTACMAS':
                                            Result = CalcStat("VSVPTacMas",L)
                                        elif SN == 'VIRTHONESTYWILL':
                                            Result = CalcStat("VSWillM",L)
                                    else:
                                        Result = CalcStat("VSCritDefL",L)
                                else:
                                    Result = CalcStat("VSTacMasH",L)
                            else:
                                Result = CalcStat("VSFateH",L)
                        elif SN > 'VIRTMERCYEVADE':
                            if SN > 'VIRTVALOURPHYMAS':
                                if SN < 'VIRTWITCRITHIT':
                                    if SN > 'VIRTWISDOMTACMAS':
                                        if SN == 'VIRTWISDOMVPPHYMAS':
                                            Result = CalcStat("VSVPPhyMas",L)
                                        elif SN == 'VIRTWISDOMVPTACMAS':
                                            Result = CalcStat("VSVPTacMas",L)
                                        elif SN == 'VIRTWISDOMWILL':
                                            Result = CalcStat("VSWillH",L)
                                    elif SN < 'VIRTWISDOMTACMAS':
                                        if SN == 'VIRTVALOURVPPHYMAS':
                                            Result = CalcStat("VSVPPhyMas",L)
                                        elif SN == 'VIRTVALOURVPTACMAS':
                                            Result = CalcStat("VSVPTacMas",L)
                                        elif SN == 'VIRTWISDOMFINESSE':
                                            Result = CalcStat("VSFinesseL",L)
                                    else:
                                        Result = CalcStat("VSTacMasM",L)
                                elif SN > 'VIRTWITCRITHIT':
                                    if SN > 'VIRTWITVPPHYMAS':
                                        if SN == 'VIRTWITVPTACMAS':
                                            Result = CalcStat("VSVPTacMas",L)
                                        elif SN == 'VIRTZEALCRITHIT':
                                            Result = CalcStat("VSCritHitL",L)
                                        elif SN == 'VIRTZEALMIGHT':
                                            Result = CalcStat("VSMightH",L)
                                    elif SN < 'VIRTWITVPPHYMAS':
                                        if SN == 'VIRTWITFINESSE':
                                            Result = CalcStat("VSFinesseH",L)
                                        elif SN == 'VIRTWITPHYMAS':
                                            Result = CalcStat("VSPhyMasL",L)
                                        elif SN == 'VIRTWITTACMAS':
                                            Result = CalcStat("VSTacMasL",L)
                                    else:
                                        Result = CalcStat("VSVPPhyMas",L)
                                else:
                                    Result = CalcStat("VSCritHitM",L)
                            elif SN < 'VIRTVALOURPHYMAS':
                                if SN < 'VIRTRNKCOST':
                                    if SN > 'VIRTPATIENCECRITHIT':
                                        if SN == 'VIRTPATIENCEEVADE':
                                            Result = CalcStat("VSEvadeM",L)
                                        elif SN == 'VIRTPATIENCEPOWER':
                                            Result = CalcStat("VSPowerH",L)
                                        elif SN == 'VIRTPATIENCEVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    elif SN < 'VIRTPATIENCECRITHIT':
                                        if SN == 'VIRTMERCYFATE':
                                            Result = CalcStat("VSFateM",L)
                                        elif SN == 'VIRTMERCYVITALITY':
                                            Result = CalcStat("VSVitalityL",L)
                                        elif SN == 'VIRTMERCYVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    else:
                                        Result = CalcStat("VSCritHitL",L)
                                elif SN > 'VIRTRNKCOST':
                                    if SN > 'VIRTTOLERANCETACMIT':
                                        if SN == 'VIRTTOLERANCEVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                        elif SN == 'VIRTVALOURCRITHIT':
                                            Result = CalcStat("VSCritHitL",L)
                                        elif SN == 'VIRTVALOURFINESSE':
                                            Result = CalcStat("VSFinesseM",L)
                                    elif SN < 'VIRTTOLERANCETACMIT':
                                        if SN == 'VIRTRNKCOSTTOT':
                                            if L <= 0:
                                                Result = 0
                                            elif 1 <= L:
                                                Result = CalcStat("VirtRnkCostTot",L-1)+CalcStat("VirtRnkCost",L)
                                        elif SN == 'VIRTTOLERANCEPHYMIT':
                                            Result = CalcStat("VSPhyMitL",L)
                                        elif SN == 'VIRTTOLERANCERESIST':
                                            Result = CalcStat("VSResistM",L)
                                    else:
                                        Result = CalcStat("VSTacMitH",L)
                                else:
                                    if L <= 0:
                                        Result = 0
                                    elif L <= 10:
                                        Result = 1000
                                    elif L <= 60:
                                        Result = RoundDblDown(RoundDbl(18.0*L+878.0,-2))
                                    elif L <= 73:
                                        Result = RoundDblDown(RoundDbl(18.75*L+878.0,-2))
                                    elif L <= 90:
                                        Result = RoundDblDown(RoundDbl(17.45*L+878.0,-2))
                                    else:
                                        Result = 2500
                            else:
                                Result = CalcStat("VSPhyMasH",L)
                        else:
                            Result = CalcStat("VSEvadeH",L)
                    elif SN < 'VIRTFIDELITYVITALITY':
                        if SN < 'TRAITPNTS':
                            if SN > 'TOMEVITALITY':
                                if SN < 'TRAIT1234CHOICE':
                                    if SN > 'TPENCHOICE':
                                        if SN == 'TPENRESIST':
                                            Result = -CalcStat("ResistT",L,CalcStat("TpenChoice",N)*2.0)
                                        elif SN == 'TRAIT123455CHOICE':
                                            if 1 <= L <= 6:
                                                Result = DataTableValue((1.0,2.0,3.0,4.0,5.0,5.0),L)
                                        elif SN == 'TRAIT12345CHOICE':
                                            if 1 <= L <= 5:
                                                Result = DataTableValue((1.0,2.0,3.0,4.0,5.0),L)
                                    elif SN < 'TPENCHOICE':
                                        if SN == 'TOMEVITALITYDEC':
                                            Result = CalcStat("TomeTotalVitalityDec",L)-CalcStat("TomeTotalVitalityDec",L-1)
                                        elif SN == 'TPENARMOUR':
                                            Result = -CalcStat("ArmourPenT",L,CalcStat("TpenChoice",N))
                                        elif SN == 'TPENBPE':
                                            Result = -CalcStat("BPET",L,CalcStat("TpenChoice",N))
                                    else:
                                        if 1 <= L:
                                            Result = DataTableValue((0.5,1.0,2.0),L)
                                elif SN > 'TRAIT1234CHOICE':
                                    if SN > 'TRAIT357912CHOICE':
                                        if SN == 'TRAIT47101316CHOICE':
                                            if 1 <= L <= 5:
                                                Result = DataTableValue((4.0,7.0,10.0,13.0,16.0),L)
                                        elif SN == 'TRAIT567810CHOICE':
                                            if 1 <= L <= 5:
                                                Result = DataTableValue((5.0,6.0,7.0,8.0,10.0),L)
                                        elif SN == 'TRAIT58121620CHOICE':
                                            if 1 <= L <= 5:
                                                Result = DataTableValue((5.0,8.0,12.0,16.0,20.0),L)
                                    elif SN < 'TRAIT357912CHOICE':
                                        if SN == 'TRAIT123CHOICE':
                                            if 1 <= L <= 3:
                                                Result = DataTableValue((1.0,2.0,3.0),L)
                                        elif SN == 'TRAIT13510CHOICE':
                                            if 1 <= L <= 4:
                                                Result = DataTableValue((1.0,3.0,5.0,10.0),L)
                                        elif SN == 'TRAIT234CHOICE':
                                            if 1 <= L <= 3:
                                                Result = DataTableValue((2.0,3.0,4.0),L)
                                    else:
                                        if 1 <= L <= 5:
                                            Result = DataTableValue((3.0,5.0,7.0,9.0,12.0),L)
                                else:
                                    if 1 <= L <= 4:
                                        Result = DataTableValue((1.0,2.0,3.0,4.0),L)
                            elif SN < 'TOMEVITALITY':
                                if SN < 'TOMEMAINDEC':
                                    if SN > 'TACRESISTT':
                                        if SN == 'TOMEFATE':
                                            Result = CalcStat("TomeFateDec",RomanRankDecode(C))
                                        elif SN == 'TOMEFATEDEC':
                                            Result = CalcStat("TomeTotalFateDec",L)-CalcStat("TomeTotalFateDec",L-1)
                                        elif SN == 'TOMEMAIN':
                                            Result = CalcStat("TomeMainDec",RomanRankDecode(C))
                                    elif SN < 'TACRESISTT':
                                        if SN == 'TACMITT':
                                            Result = EquSng(StatLinInter("PntMPTacMit","TraitPntS","MitMediumPRatPB","AdjTraitMit",L,N,2))
                                        elif SN == 'TACRESIST':
                                            Result = CalcStat("ResistAdd",L,N)
                                    else:
                                        Result = CalcStat("ResistAddT",L,N)
                                elif SN > 'TOMEMAINDEC':
                                    if SN > 'TOMETOTALMAIN':
                                        if SN == 'TOMETOTALMAINDEC':
                                            Result = CalcStat("MainT",CalcStat("TomeTotalLevel",L),2.0)
                                        elif SN == 'TOMETOTALVITALITY':
                                            Result = CalcStat("TomeTotalVitalityDec",RomanRankDecode(C))
                                        elif SN == 'TOMETOTALVITALITYDEC':
                                            Result = CalcStat("VitalityT",CalcStat("TomeTotalLevel",L),2.0)
                                    elif SN < 'TOMETOTALMAIN':
                                        if SN == 'TOMETOTALFATE':
                                            Result = CalcStat("TomeTotalFateDec",RomanRankDecode(C))
                                        elif SN == 'TOMETOTALFATEDEC':
                                            Result = CalcStat("FateT",CalcStat("TomeTotalLevel",L),2.0)
                                        elif SN == 'TOMETOTALLEVEL':
                                            if 1 <= L <= 23:
                                                Result = DataTableValue((4,15,27,38,48,54,60,63,67,71,75,78,85,90,95,98,101,104,106,110,114,116,121),L)
                                    else:
                                        Result = CalcStat("TomeTotalMainDec",RomanRankDecode(C))
                                else:
                                    Result = CalcStat("TomeTotalMainDec",L)-CalcStat("TomeTotalMainDec",L-1)
                            else:
                                Result = CalcStat("TomeVitalityDec",RomanRankDecode(C))
                        elif SN > 'TRAITPNTS':
                            if SN > 'VIRTCONFIDENCEVPTACMAS':
                                if SN < 'VIRTDISCIPLINERESIST':
                                    if SN > 'VIRTDETERMINATIONVPPHYMAS':
                                        if SN == 'VIRTDETERMINATIONVPTACMAS':
                                            Result = CalcStat("VSVPTacMas",L)
                                        elif SN == 'VIRTDISCIPLINEINHEAL':
                                            Result = CalcStat("VSInHealM",L)
                                        elif SN == 'VIRTDISCIPLINEPHYMIT':
                                            Result = CalcStat("VSPhyMitL",L)
                                    elif SN < 'VIRTDETERMINATIONVPPHYMAS':
                                        if SN == 'VIRTDETERMINATIONAGILITY':
                                            Result = CalcStat("VSAgilityH",L)
                                        elif SN == 'VIRTDETERMINATIONCRITHIT':
                                            Result = CalcStat("VSCritHitL",L)
                                        elif SN == 'VIRTDETERMINATIONPHYMAS':
                                            Result = CalcStat("VSPhyMasM",L)
                                    else:
                                        Result = CalcStat("VSVPPhyMas",L)
                                elif SN > 'VIRTDISCIPLINERESIST':
                                    if SN > 'VIRTEMPATHYRESIST':
                                        if SN == 'VIRTEMPATHYVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                        elif SN == 'VIRTFIDELITYPHYMIT':
                                            Result = CalcStat("VSPhyMitL",L)
                                        elif SN == 'VIRTFIDELITYTACMIT':
                                            Result = CalcStat("VSTacMitH",L)
                                    elif SN < 'VIRTEMPATHYRESIST':
                                        if SN == 'VIRTDISCIPLINEVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                        elif SN == 'VIRTEMPATHYARMOUR':
                                            Result = CalcStat("VSArmourH",L)
                                        elif SN == 'VIRTEMPATHYCRITDEF':
                                            Result = CalcStat("VSCritDefM",L)
                                    else:
                                        Result = CalcStat("VSResistL",L)
                                else:
                                    Result = CalcStat("VSResistH",L)
                            elif SN < 'VIRTCONFIDENCEVPTACMAS':
                                if SN < 'VIRTCOMPASSIONARMOUR':
                                    if SN > 'VIRTCHARITYPHYMIT':
                                        if SN == 'VIRTCHARITYRESIST':
                                            Result = CalcStat("VSResistH",L)
                                        elif SN == 'VIRTCHARITYVITALITY':
                                            Result = CalcStat("VSVitalityL",L)
                                        elif SN == 'VIRTCHARITYVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    elif SN < 'VIRTCHARITYPHYMIT':
                                        if SN == 'TRAITPNTSVITAL':
                                            Result = ((1,25,50,60,65,75,85,95,100,105,115,120,130,140,141,150,151,160,161,170),(1,25,50,60,65,75,85,95,100,105,115,120,130,140,141,150,151,160,161,170))
                                        elif SN == 'VARMOUR':
                                            Result = RoundDbl(StatLinInter("PntMPArmourVirtues","ItemPntS","MitLightPRatPB","AdjItemMit",L,N,2),0)
                                    else:
                                        Result = CalcStat("VSPhyMitM",L)
                                elif SN > 'VIRTCOMPASSIONARMOUR':
                                    if SN > 'VIRTCONFIDENCECRITHIT':
                                        if SN == 'VIRTCONFIDENCEEVADE':
                                            Result = CalcStat("VSEvadeL",L)
                                        elif SN == 'VIRTCONFIDENCEFINESSE':
                                            Result = CalcStat("VSFinesseM",L)
                                        elif SN == 'VIRTCONFIDENCEVPPHYMAS':
                                            Result = CalcStat("VSVPPhyMas",L)
                                    elif SN < 'VIRTCONFIDENCECRITHIT':
                                        if SN == 'VIRTCOMPASSIONPHYMIT':
                                            Result = CalcStat("VSPhyMitH",L)
                                        elif SN == 'VIRTCOMPASSIONTACMIT':
                                            Result = CalcStat("VSTacMitM",L)
                                        elif SN == 'VIRTCOMPASSIONVPMORALE':
                                            Result = CalcStat("VSVPMorale",L)
                                    else:
                                        Result = CalcStat("VSCritHitH",L)
                                else:
                                    Result = CalcStat("VSArmourL",L)
                            else:
                                Result = CalcStat("VSVPTacMas",L)
                        else:
                            Result = ((1,25,50,60,65,75,85,95,100,105,115,120,130,131,140,141,150,151,160),(1,25,50,60,65,75,85,95,100,105,115,120,130,131,140,141,150,151,160))
                    else:
                        Result = CalcStat("VSVitalityM",L)
                elif SN > 'VIRTZEALPHYMAS':
                    if SN > 'VSPOWERM':
                        if SN < 'WARDENCDBASEFATE':
                            if SN > 'VSVPTACMAS':
                                if SN < 'WARDENCDAGILITYTOPHYMAS':
                                    if SN > 'WARDENCDAGILITYTOBLOCK':
                                        if SN == 'WARDENCDAGILITYTOCRITHIT':
                                            Result = 1.0
                                        elif SN == 'WARDENCDAGILITYTOOUTHEAL':
                                            Result = 3.0
                                        elif SN == 'WARDENCDAGILITYTOPARRY':
                                            Result = 1.0
                                    elif SN < 'WARDENCDAGILITYTOBLOCK':
                                        if SN == 'VSWILLH':
                                            Result = CalcStat("VMHigh",L,"Will")
                                        elif SN == 'VSWILLL':
                                            Result = CalcStat("VMLow",L,"Will")
                                        elif SN == 'VSWILLM':
                                            Result = CalcStat("VMMedium",L,"Will")
                                    else:
                                        Result = 2.0
                                elif SN > 'WARDENCDAGILITYTOPHYMAS':
                                    if SN > 'WARDENCDARMOURTONONPHYMIT':
                                        if SN == 'WARDENCDARMOURTOTACMIT':
                                            Result = 0.2
                                        elif SN == 'WARDENCDARMOURTYPE':
                                            Result = 2
                                        elif SN == 'WARDENCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityH",L)
                                    elif SN < 'WARDENCDARMOURTONONPHYMIT':
                                        if SN == 'WARDENCDAGILITYTOPHYMIT':
                                            Result = 1.0
                                        elif SN == 'WARDENCDAGILITYTOTACMIT':
                                            Result = 1.0
                                        elif SN == 'WARDENCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                    else:
                                        Result = 0.2
                                else:
                                    Result = 3.0
                            elif SN < 'VSVPTACMAS':
                                if SN < 'VSTACMITH':
                                    if SN > 'VSRESISTM':
                                        if SN == 'VSTACMASH':
                                            Result = CalcStat("VMHigh",L,"TacMas")
                                        elif SN == 'VSTACMASL':
                                            Result = CalcStat("VMLow",L,"TacMas")
                                        elif SN == 'VSTACMASM':
                                            Result = CalcStat("VMMedium",L,"TacMas")
                                    elif SN < 'VSRESISTM':
                                        if SN == 'VSRESISTH':
                                            Result = CalcStat("VMHigh",L,"Resist")
                                        elif SN == 'VSRESISTL':
                                            Result = CalcStat("VMLow",L,"Resist")
                                    else:
                                        Result = CalcStat("VMMedium",L,"Resist")
                                elif SN > 'VSTACMITH':
                                    if SN > 'VSVITALITYL':
                                        if SN == 'VSVITALITYM':
                                            Result = CalcStat("VMMedium",L,"Vitality")
                                        elif SN == 'VSVPMORALE':
                                            Result = CalcStat("VMMoralePsv",L)
                                        elif SN == 'VSVPPHYMAS':
                                            Result = CalcStat("VMMasteryPsv",L)
                                    elif SN < 'VSVITALITYL':
                                        if SN == 'VSTACMITL':
                                            Result = CalcStat("VMLow",L,"TacMit")
                                        elif SN == 'VSTACMITM':
                                            Result = CalcStat("VMMedium",L,"TacMit")
                                        elif SN == 'VSVITALITYH':
                                            Result = CalcStat("VMHigh",L,"Vitality")
                                    else:
                                        Result = CalcStat("VMLow",L,"Vitality")
                                else:
                                    Result = CalcStat("VMHigh",L,"TacMit")
                            else:
                                Result = CalcStat("VMMasteryPsv",L)
                        elif SN > 'WARDENCDBASEFATE':
                            if SN > 'WARDENCDFATETOPOWER':
                                if SN < 'WARDENCDPHYMITTONONPHYMIT':
                                    if SN > 'WARDENCDMIGHTTOFINESSE':
                                        if SN == 'WARDENCDMIGHTTOOUTHEAL':
                                            Result = 2.0
                                        elif SN == 'WARDENCDMIGHTTOPHYMAS':
                                            Result = 2.0
                                        elif SN == 'WARDENCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                    elif SN < 'WARDENCDMIGHTTOFINESSE':
                                        if SN == 'WARDENCDHASPOWER':
                                            Result = 1
                                        elif SN == 'WARDENCDMIGHTTOBLOCK':
                                            Result = 1.0
                                        elif SN == 'WARDENCDMIGHTTOCRITHIT':
                                            Result = 1.5
                                    else:
                                        Result = 1.5
                                elif SN > 'WARDENCDPHYMITTONONPHYMIT':
                                    if SN > 'WARDENCDVITALITYTONCMR':
                                        if SN == 'WARDENCDWILLTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'WARDENCDWILLTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'WARDENCDWILLTOPHYMAS':
                                            Result = 1.0
                                    elif SN < 'WARDENCDVITALITYTONCMR':
                                        if SN == 'WARDENCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'WARDENCDVITALITYTOICMR':
                                            Result = 0.012
                                        elif SN == 'WARDENCDVITALITYTOMORALE':
                                            Result = 4.5
                                    else:
                                        Result = 0.12
                                else:
                                    Result = 1.0
                            elif SN < 'WARDENCDFATETOPOWER':
                                if SN < 'WARDENCDBASEVITALITY':
                                    if SN > 'WARDENCDBASEMORALE':
                                        if SN == 'WARDENCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRH",L)
                                        elif SN == 'WARDENCDBASENCPR':
                                            Result = CalcStat("ClassBaseNCPR",L)
                                        elif SN == 'WARDENCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                    elif SN < 'WARDENCDBASEMORALE':
                                        if SN == 'WARDENCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRH",L)
                                        elif SN == 'WARDENCDBASEICPR':
                                            Result = CalcStat("ClassBaseICPR",L)
                                        elif SN == 'WARDENCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightM",L)
                                    else:
                                        Result = CalcStat("ClassBaseMorale",L)
                                elif SN > 'WARDENCDBASEVITALITY':
                                    if SN > 'WARDENCDCALCTYPETACMIT':
                                        if SN == 'WARDENCDCANBLOCK':
                                            Result = 1
                                        elif SN == 'WARDENCDFATETOICPR':
                                            Result = 0.015
                                        elif SN == 'WARDENCDFATETONCPR':
                                            Result = 0.15
                                    elif SN < 'WARDENCDCALCTYPETACMIT':
                                        if SN == 'WARDENCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillL",L)
                                        elif SN == 'WARDENCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                        elif SN == 'WARDENCDCALCTYPENONPHYMIT':
                                            Result = 13
                                    else:
                                        Result = 26
                                else:
                                    Result = CalcStat("ClassBaseVitality",L)
                            else:
                                Result = 1.5
                        else:
                            Result = CalcStat("ClassBaseFate",L)
                    elif SN < 'VSPOWERM':
                        if SN < 'VSCRITHITL':
                            if SN > 'VMORALE':
                                if SN < 'VSAGILITYM':
                                    if SN > 'VRNKLVLCAP':
                                        if SN == 'VRNKTOILVL':
                                            if 1 <= L <= 160:
                                                Result = RoundDbl(LinInter(((1,38,48,49,50,51,52,53,55,68,160),(4,78,178,190,210,222,236,260,292,396,856)),L))
                                        elif SN == 'VSAGILITYH':
                                            Result = CalcStat("VMHigh",L,"Agility")
                                        elif SN == 'VSAGILITYL':
                                            Result = CalcStat("VMLow",L,"Agility")
                                    elif SN < 'VRNKLVLCAP':
                                        if SN == 'VPSVMORALE':
                                            Result = EquSng(StatLinInter("PntMPMoraleVirtues","ItemPntSVirtueMorale","ProgBHealth","VPsvMoraleAdj",L,N,2))
                                        elif SN == 'VPSVMORALEADJ':
                                            if 550 <= L <= 599:
                                                Result = 1.39/1.5
                                            elif 600 <= L <= 649:
                                                Result = 1.35/1.5
                                            else:
                                                Result = CalcStat("AdjVirtueMorale",L)
                                        elif SN == 'VRNKCAP':
                                            Result = 100
                                    else:
                                        if L <= 4:
                                            Result = 2.0
                                        elif L <= 110:
                                            Result = RoundDblDown(L/2.0,0)
                                        elif L <= 139:
                                            Result = 1.0*L-55.0
                                        elif L <= 140:
                                            Result = 1.0*L-54.0
                                        elif L <= 149:
                                            Result = 1.0*L-53.0
                                        elif L <= 150:
                                            Result = 1.0*L-52.0
                                        elif L <= 159:
                                            Result = RoundDbl(LinFmod(1.0,97.6,105.0,151,159,L),0)
                                        else:
                                            Result = 108.0
                                elif SN > 'VSAGILITYM':
                                    if SN > 'VSCRITDEFH':
                                        if SN == 'VSCRITDEFL':
                                            Result = CalcStat("VMLow",L,"CritDef")
                                        elif SN == 'VSCRITDEFM':
                                            Result = CalcStat("VMMedium",L,"CritDef")
                                        elif SN == 'VSCRITHITH':
                                            Result = CalcStat("VMHigh",L,"CritHit")
                                    elif SN < 'VSCRITDEFH':
                                        if SN == 'VSARMOURH':
                                            Result = CalcStat("VMHigh",L,"Varmour")
                                        elif SN == 'VSARMOURL':
                                            Result = CalcStat("VMLow",L,"Varmour")
                                        elif SN == 'VSARMOURM':
                                            Result = CalcStat("VMMedium",L,"Varmour")
                                    else:
                                        Result = CalcStat("VMHigh",L,"CritDef")
                                else:
                                    Result = CalcStat("VMMedium",L,"Agility")
                            elif SN < 'VMORALE':
                                if SN < 'VITALITYT':
                                    if SN > 'VITALITY':
                                        if SN == 'VITALITYC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("VitalityCI",CalcStat("VitalityCILvlFilter",L,N),N),2)
                                        elif SN == 'VITALITYCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPVitalityC","ItemPntSVital","ProgBHealth","AdjCreepHealth",L,N))
                                        elif SN == 'VITALITYCILVLFILTER':
                                            Result = TranslateValue((0,),(565,),N)
                                    elif SN < 'VITALITY':
                                        if SN == 'VIRTZEALVPPHYMAS':
                                            Result = CalcStat("VSVPPhyMas",L)
                                        elif SN == 'VIRTZEALVPTACMAS':
                                            Result = CalcStat("VSVPTacMas",L)
                                    else:
                                        Result = RoundDblDown(StatLinInter("PntMPVitality","ItemPntSVital","ProgBHealth","AdjItemHealth",L,N,2),0)
                                elif SN > 'VITALITYT':
                                    if SN > 'VMLOW':
                                        if SN == 'VMMASTERYPSV':
                                            if 1 <= L:
                                                Result = CalcStat("VMastery",CalcStat("VRnkToILvl",L),0.2)
                                        elif SN == 'VMMEDIUM':
                                            if 1 <= L:
                                                Result = CalcStat(C,CalcStat("VRnkToILvl",L),1.0)
                                        elif SN == 'VMMORALEPSV':
                                            if 1 <= L:
                                                Result = CalcStat("VPsvMorale",CalcStat("VRnkToILvl",L),0.3)
                                    elif SN < 'VMLOW':
                                        if SN == 'VMASTERY':
                                            Result = EquSng(StatLinInter("PntMPMastery","ItemPntSVirtueMastery","OutDmgPRatPB","AdjVirtueMas",L,N,2))
                                        elif SN == 'VMASTERYOLD':
                                            Result = CalcStat("VMastery",L,N)
                                        elif SN == 'VMHIGH':
                                            if 1 <= L:
                                                Result = CalcStat(C,CalcStat("VRnkToILvl",L),2.0)
                                    else:
                                        if 1 <= L:
                                            Result = CalcStat(C,CalcStat("VRnkToILvl",L),0.6)
                                else:
                                    Result = RoundDblDown(StatLinInter("PntMPVitalityT","TraitPntSVital","ProgBHealth","AdjTraitHealth",L,N,2),0)
                            else:
                                Result = EquSng(StatLinInter("PntMPMoraleVirtues","ItemPntSVirtueMorale","ProgBHealth","AdjVirtueMorale",L,N,2))
                        elif SN > 'VSCRITHITL':
                            if SN > 'VSINHEALL':
                                if SN < 'VSPHYMASH':
                                    if SN > 'VSMIGHTM':
                                        if SN == 'VSMORALEH':
                                            Result = CalcStat("VMHigh",L,"VMorale")
                                        elif SN == 'VSMORALEL':
                                            Result = CalcStat("VMLow",L,"VMorale")
                                        elif SN == 'VSMORALEM':
                                            Result = CalcStat("VMMedium",L,"VMorale")
                                    elif SN < 'VSMIGHTM':
                                        if SN == 'VSINHEALM':
                                            Result = CalcStat("VMMedium",L,"InHeal")
                                        elif SN == 'VSMIGHTH':
                                            Result = CalcStat("VMHigh",L,"Might")
                                        elif SN == 'VSMIGHTL':
                                            Result = CalcStat("VMLow",L,"Might")
                                    else:
                                        Result = CalcStat("VMMedium",L,"Might")
                                elif SN > 'VSPHYMASH':
                                    if SN > 'VSPHYMITL':
                                        if SN == 'VSPHYMITM':
                                            Result = CalcStat("VMMedium",L,"PhyMit")
                                        elif SN == 'VSPOWERH':
                                            Result = CalcStat("VMHigh",L,"Power")
                                        elif SN == 'VSPOWERL':
                                            Result = CalcStat("VMLow",L,"Power")
                                    elif SN < 'VSPHYMITL':
                                        if SN == 'VSPHYMASL':
                                            Result = CalcStat("VMLow",L,"PhyMas")
                                        elif SN == 'VSPHYMASM':
                                            Result = CalcStat("VMMedium",L,"PhyMas")
                                        elif SN == 'VSPHYMITH':
                                            Result = CalcStat("VMHigh",L,"PhyMit")
                                    else:
                                        Result = CalcStat("VMLow",L,"PhyMit")
                                else:
                                    Result = CalcStat("VMHigh",L,"PhyMas")
                            elif SN < 'VSINHEALL':
                                if SN < 'VSFATEM':
                                    if SN > 'VSEVADEL':
                                        if SN == 'VSEVADEM':
                                            Result = CalcStat("VMMedium",L,"Evade")
                                        elif SN == 'VSFATEH':
                                            Result = CalcStat("VMHigh",L,"Fate")
                                        elif SN == 'VSFATEL':
                                            Result = CalcStat("VMLow",L,"Fate")
                                    elif SN < 'VSEVADEL':
                                        if SN == 'VSCRITHITM':
                                            Result = CalcStat("VMMedium",L,"CritHit")
                                        elif SN == 'VSEVADEH':
                                            Result = CalcStat("VMHigh",L,"Evade")
                                    else:
                                        Result = CalcStat("VMLow",L,"Evade")
                                elif SN > 'VSFATEM':
                                    if SN > 'VSICMRH':
                                        if SN == 'VSICMRL':
                                            Result = CalcStat("VMLow",L,"ICMR")
                                        elif SN == 'VSICMRM':
                                            Result = CalcStat("VMMedium",L,"ICMR")
                                        elif SN == 'VSINHEALH':
                                            Result = CalcStat("VMHigh",L,"InHeal")
                                    elif SN < 'VSICMRH':
                                        if SN == 'VSFINESSEH':
                                            Result = CalcStat("VMHigh",L,"Finesse")
                                        elif SN == 'VSFINESSEL':
                                            Result = CalcStat("VMLow",L,"Finesse")
                                        elif SN == 'VSFINESSEM':
                                            Result = CalcStat("VMMedium",L,"Finesse")
                                    else:
                                        Result = CalcStat("VMHigh",L,"ICMR")
                                else:
                                    Result = CalcStat("VMMedium",L,"Fate")
                            else:
                                Result = CalcStat("VMLow",L,"InHeal")
                        else:
                            Result = CalcStat("VMLow",L,"CritHit")
                    else:
                        Result = CalcStat("VMMedium",L,"Power")
                else:
                    Result = CalcStat("VSPhyMasM",L)
            else:
                Result = 1.5
        else:
            Result = CalcStat("MitMediumPRatPCapR",L)
    elif SN < 'MINCOMPOSURERESIST':
        if SN < 'CPTBLADECRITDEF':
            if SN > 'BRAWLERCDMIGHTTOPHYMAS':
                if SN < 'CHAMPIONCDAGILITYTOFINESSE':
                    if SN > 'BURGLARCDMIGHTTOOUTHEAL':
                        if SN < 'CAPTAINCDBASENCPR':
                            if SN > 'CAPTAINCDAGILITYTOCRITHIT':
                                if SN < 'CAPTAINCDARMOURTYPE':
                                    if SN > 'CAPTAINCDAGILITYTOTACMAS':
                                        if SN == 'CAPTAINCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                        elif SN == 'CAPTAINCDARMOURTOTACMIT':
                                            Result = 0.2
                                    elif SN < 'CAPTAINCDAGILITYTOTACMAS':
                                        if SN == 'CAPTAINCDAGILITYTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDAGILITYTOPARRY':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDAGILITYTOPHYMAS':
                                            Result = 2.0
                                    else:
                                        Result = 2.0
                                elif SN > 'CAPTAINCDARMOURTYPE':
                                    if SN > 'CAPTAINCDBASEICPR':
                                        if SN == 'CAPTAINCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightH",L)
                                        elif SN == 'CAPTAINCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                        elif SN == 'CAPTAINCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRM",L)
                                    elif SN < 'CAPTAINCDBASEICPR':
                                        if SN == 'CAPTAINCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityL",L)
                                        elif SN == 'CAPTAINCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                        elif SN == 'CAPTAINCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRM",L)
                                    else:
                                        Result = CalcStat("ClassBaseICPR",L)
                                else:
                                    Result = 3
                            elif SN < 'CAPTAINCDAGILITYTOCRITHIT':
                                if SN < 'BURGLARCDVITALITYTONCMR':
                                    if SN > 'BURGLARCDPHYMITTONONPHYMIT':
                                        if SN == 'BURGLARCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'BURGLARCDVITALITYTOICMR':
                                            Result = 0.012
                                        elif SN == 'BURGLARCDVITALITYTOMORALE':
                                            Result = 4.5
                                    elif SN < 'BURGLARCDPHYMITTONONPHYMIT':
                                        if SN == 'BURGLARCDMIGHTTOPHYMAS':
                                            Result = 2.0
                                        elif SN == 'BURGLARCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'BURGLARCDVITALITYTONCMR':
                                    if SN > 'BURGLARCDWILLTOPHYMAS':
                                        if SN == 'BURGLARCDWILLTOPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BURGLARCDWILLTORESIST':
                                            Result = 1.0
                                        elif SN == 'C':
                                            Result = C
                                    elif SN < 'BURGLARCDWILLTOPHYMAS':
                                        if SN == 'BURGLARCDWILLTOCRITHIT':
                                            Result = 0.5
                                        elif SN == 'BURGLARCDWILLTOFINESSE':
                                            Result = 1.5
                                        elif SN == 'BURGLARCDWILLTOOUTHEAL':
                                            Result = 2.0
                                    else:
                                        Result = 2.0
                                else:
                                    Result = 0.12
                            else:
                                Result = 2.0
                        elif SN > 'CAPTAINCDBASENCPR':
                            if SN > 'CAPTAINCDMIGHTTOPHYMIT':
                                if SN < 'CAPTAINCDVITALITYTONCMR':
                                    if SN > 'CAPTAINCDPHYMITTONONPHYMIT':
                                        if SN == 'CAPTAINCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDVITALITYTOICMR':
                                            Result = 0.012
                                        elif SN == 'CAPTAINCDVITALITYTOMORALE':
                                            Result = 4.5
                                    elif SN < 'CAPTAINCDPHYMITTONONPHYMIT':
                                        if SN == 'CAPTAINCDMIGHTTOTACMAS':
                                            Result = 3.0
                                        elif SN == 'CAPTAINCDMIGHTTOTACMIT':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'CAPTAINCDVITALITYTONCMR':
                                    if SN > 'CAPTAINCDWILLTORESIST':
                                        if SN == 'CAPTAINCDWILLTOTACMAS':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDWILLTOTACMIT':
                                            Result = 1.5
                                        elif SN == 'CHAMPIONCDAGILITYTOCRITHIT':
                                            Result = 2.0
                                    elif SN < 'CAPTAINCDWILLTORESIST':
                                        if SN == 'CAPTAINCDWILLTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDWILLTOPHYMAS':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDWILLTOPHYMIT':
                                            Result = 1.5
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 0.12
                            elif SN < 'CAPTAINCDMIGHTTOPHYMIT':
                                if SN < 'CAPTAINCDFATETOICPR':
                                    if SN > 'CAPTAINCDCALCTYPECOMPHYMIT':
                                        if SN == 'CAPTAINCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'CAPTAINCDCALCTYPETACMIT':
                                            Result = 27
                                        elif SN == 'CAPTAINCDCANBLOCK':
                                            if 15 <= L:
                                                Result = 1
                                    elif SN < 'CAPTAINCDCALCTYPECOMPHYMIT':
                                        if SN == 'CAPTAINCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                        elif SN == 'CAPTAINCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                        elif SN == 'CAPTAINCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillM",L)
                                    else:
                                        Result = 14
                                elif SN > 'CAPTAINCDFATETOICPR':
                                    if SN > 'CAPTAINCDMIGHTTOBLOCK':
                                        if SN == 'CAPTAINCDMIGHTTOCRITHIT':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDMIGHTTOPARRY':
                                            Result = 1.0
                                        elif SN == 'CAPTAINCDMIGHTTOPHYMAS':
                                            Result = 3.0
                                    elif SN < 'CAPTAINCDMIGHTTOBLOCK':
                                        if SN == 'CAPTAINCDFATETONCPR':
                                            Result = 0.15
                                        elif SN == 'CAPTAINCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'CAPTAINCDHASPOWER':
                                            Result = 1
                                    else:
                                        Result = 2.0
                                else:
                                    Result = 0.015
                            else:
                                Result = 1.0
                        else:
                            Result = CalcStat("ClassBaseNCPR",L)
                    elif SN < 'BURGLARCDMIGHTTOOUTHEAL':
                        if SN < 'BURGLARCDAGILITYTOEVADE':
                            if SN > 'BRGALLINFINESSE':
                                if SN < 'BRWMIGHTINCREASE':
                                    if SN > 'BRWDEFPOSTUREPHYMAS':
                                        if SN == 'BRWINNSTRCLEVTECHFINESSE':
                                            Result = CalcStat("FinesseT",L,CalcStat("Trait13510Choice",N)*0.2)
                                        elif SN == 'BRWINNSTRPRECISIONCRITHIT':
                                            Result = CalcStat("CritHitT",L,CalcStat("Trait13510Choice",N)*0.2)
                                        elif SN == 'BRWMAELSTROMMIGHT':
                                            Result = CalcStat("MightT",L,2.0)
                                    elif SN < 'BRWDEFPOSTUREPHYMAS':
                                        if SN == 'BRGREVWEAKNFINESSE':
                                            Result = -CalcStat("FinesseT",L,0.4)
                                        elif SN == 'BRGSMALLSNAGFINESSE':
                                            Result = -CalcStat("FinesseT",L,0.8)
                                        elif SN == 'BRWAGGPOSTUREPHYMIT':
                                            Result = -CalcStat("PhyMitT",L,3.0)
                                    else:
                                        Result = -CalcStat("PhyMasT",L,4.0)
                                elif SN > 'BRWMIGHTINCREASE':
                                    if SN > 'BRWSHAREISHEAVYCRITHIT':
                                        if SN == 'BRWTACMIT':
                                            Result = CalcStat("TacMitT",L,CalcStat("Trait12345Choice",N)*0.4)
                                        elif SN == 'BRWVITALITYINCREASE':
                                            Result = CalcStat("VitalityT",L,CalcStat("Trait567810Choice",N)*0.4)
                                        elif SN == 'BURGLARCDAGILITYTOCRITHIT':
                                            Result = 1.0
                                    elif SN < 'BRWSHAREISHEAVYCRITHIT':
                                        if SN == 'BRWRETINTENSITYCRITHIT':
                                            Result = CalcStat("CritHitT",L,CalcStat("Trait234Choice",N))
                                        elif SN == 'BRWRETPRECISIONFINESSE':
                                            Result = CalcStat("FinesseT",L,CalcStat("Trait234Choice",N))
                                        elif SN == 'BRWSHAREISBALANCEFINESSE':
                                            Result = CalcStat("BrwInnStrClevTechFinesse",L,3)
                                    else:
                                        Result = CalcStat("BrwInnStrPrecisionCritHit",L,3)
                                else:
                                    Result = CalcStat("MightT",L,CalcStat("Trait567810Choice",N)*0.4)
                            elif SN < 'BRGALLINFINESSE':
                                if SN < 'BRAWLERCDVITALITYTOMORALE':
                                    if SN > 'BRAWLERCDPHYMITTOCOMPHYMIT':
                                        if SN == 'BRAWLERCDPHYMITTONONPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BRAWLERCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'BRAWLERCDVITALITYTOICMR':
                                            Result = 0.012
                                    elif SN < 'BRAWLERCDPHYMITTOCOMPHYMIT':
                                        if SN == 'BRAWLERCDMIGHTTOPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BRAWLERCDMIGHTTOTACMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'BRAWLERCDVITALITYTOMORALE':
                                    if SN > 'BRAWLERCDWILLTOPHYMAS':
                                        if SN == 'BRAWLERCDWILLTOPHYMIT':
                                            Result = 1.5
                                        elif SN == 'BRAWLERCDWILLTORESIST':
                                            Result = 1.0
                                        elif SN == 'BRAWLERCDWILLTOTACMIT':
                                            Result = 1.5
                                    elif SN < 'BRAWLERCDWILLTOPHYMAS':
                                        if SN == 'BRAWLERCDVITALITYTONCMR':
                                            Result = 0.12
                                        elif SN == 'BRAWLERCDWILLTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'BRAWLERCDWILLTOOUTHEAL':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 4.5
                            else:
                                Result = CalcStat("Finesse",L,2.0)
                        elif SN > 'BURGLARCDAGILITYTOEVADE':
                            if SN > 'BURGLARCDBASEMORALE':
                                if SN < 'BURGLARCDCALCTYPETACMIT':
                                    if SN > 'BURGLARCDBASEVITALITY':
                                        if SN == 'BURGLARCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillL",L)
                                        elif SN == 'BURGLARCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                        elif SN == 'BURGLARCDCALCTYPENONPHYMIT':
                                            Result = 13
                                    elif SN < 'BURGLARCDBASEVITALITY':
                                        if SN == 'BURGLARCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRL",L)
                                        elif SN == 'BURGLARCDBASENCPR':
                                            Result = CalcStat("ClassBaseNCPR",L)
                                        elif SN == 'BURGLARCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                    else:
                                        Result = CalcStat("ClassBaseVitality",L)
                                elif SN > 'BURGLARCDCALCTYPETACMIT':
                                    if SN > 'BURGLARCDHASPOWER':
                                        if SN == 'BURGLARCDMIGHTTOCRITHIT':
                                            Result = 1.5
                                        elif SN == 'BURGLARCDMIGHTTOEVADE':
                                            Result = 1.0
                                        elif SN == 'BURGLARCDMIGHTTOFINESSE':
                                            Result = 1.5
                                    elif SN < 'BURGLARCDHASPOWER':
                                        if SN == 'BURGLARCDFATETOICPR':
                                            Result = 0.015
                                        elif SN == 'BURGLARCDFATETONCPR':
                                            Result = 0.15
                                        elif SN == 'BURGLARCDFATETOPOWER':
                                            Result = 1.5
                                    else:
                                        Result = 1
                                else:
                                    Result = 26
                            elif SN < 'BURGLARCDBASEMORALE':
                                if SN < 'BURGLARCDARMOURTONONPHYMIT':
                                    if SN > 'BURGLARCDAGILITYTOPHYMAS':
                                        if SN == 'BURGLARCDAGILITYTOPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BURGLARCDAGILITYTOTACMIT':
                                            Result = 1.0
                                        elif SN == 'BURGLARCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                    elif SN < 'BURGLARCDAGILITYTOPHYMAS':
                                        if SN == 'BURGLARCDAGILITYTOOUTHEAL':
                                            Result = 3.0
                                        elif SN == 'BURGLARCDAGILITYTOPARRY':
                                            Result = 1.0
                                    else:
                                        Result = 3.0
                                elif SN > 'BURGLARCDARMOURTONONPHYMIT':
                                    if SN > 'BURGLARCDBASEFATE':
                                        if SN == 'BURGLARCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRL",L)
                                        elif SN == 'BURGLARCDBASEICPR':
                                            Result = CalcStat("ClassBaseICPR",L)
                                        elif SN == 'BURGLARCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightM",L)
                                    elif SN < 'BURGLARCDBASEFATE':
                                        if SN == 'BURGLARCDARMOURTOTACMIT':
                                            Result = 0.2
                                        elif SN == 'BURGLARCDARMOURTYPE':
                                            Result = 2
                                        elif SN == 'BURGLARCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityH",L)
                                    else:
                                        Result = CalcStat("ClassBaseFate",L)
                                else:
                                    Result = 0.2
                            else:
                                Result = CalcStat("ClassBaseMorale",L)
                        else:
                            Result = 2.0
                    else:
                        Result = 2.0
                elif SN > 'CHAMPIONCDAGILITYTOFINESSE':
                    if SN > 'CLASSBASEICMRL':
                        if SN < 'COMBATBASETACDPSRAW':
                            if SN > 'CLASSBASEWILLL':
                                if SN < 'COMBATBASEPHYDPSRAW':
                                    if SN > 'COMBATBASEPHYDPS':
                                        if SN == 'COMBATBASEPHYDPSBASE':
                                            Result = 1.08*CalcStat("ProgBDamage",L)
                                        elif SN == 'COMBATBASEPHYDPSITEMBASE':
                                            Result = CalcStat("CombatBasePhyDPSBase",L)
                                        elif SN == 'COMBATBASEPHYDPSITEMPNTS':
                                            Result = ((1,50,60,65,75,125,175,200,222,300,301,350,351,400,401,450,451,500,501,550,551,600,601,650),(1,50,60,65,75,85,95,100,105,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170))
                                    elif SN < 'COMBATBASEPHYDPS':
                                        if SN == 'CLASSBASEWILLM':
                                            Result = RoundDbl(CalcStat("DirectRatingsOld",L,1.0))
                                        elif SN == 'CLASSNAME':
                                            Result = TranslateValue((23,24,31,40,52,71,126,127,128,162,172,179,185,192,193,194,214,215,216,217),("Guardian","Captain","Minstrel","Burglar","Warleader","Reaver","Stalker","Weaver","Defiler","Hunter","Champion","Blackarrow","LoreMaster","Chicken","RuneKeeper","Warden","Beorning","Brawler","Mariner","Sorceress",""),L)
                                        elif SN == 'CLOTHARMOUR':
                                            if L <= 50:
                                                Result = 1.0*L
                                            else:
                                                Result = 50.0
                                    else:
                                        Result = EquSng(DecSng(CalcStat("CombatBasePhyDPSRaw",L,N)))
                                elif SN > 'COMBATBASEPHYDPSRAW':
                                    if SN > 'COMBATBASETACDPSBYLEVELRAW':
                                        if SN == 'COMBATBASETACDPSITEMBASE':
                                            Result = CalcStat("CombatBaseTacDPSBase",L)-CalcStat("CombatBaseTacDPSByLevelRaw",L)
                                        elif SN == 'COMBATBASETACDPSITEMPNTS':
                                            Result = ((1,50,60,65,75,125,175,200,222,299,300,349,350,399,400,449,450,499,500,549,550,599,600,649),(1,50,60,65,75,85,95,100,105,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170))
                                        elif SN == 'COMBATBASETACDPSNOCLASS':
                                            if L <= 50:
                                                Result = 1.0*L
                                            else:
                                                Result = CalcStat("CombatBaseTacDPSNoClass",50)
                                    elif SN < 'COMBATBASETACDPSBYLEVELRAW':
                                        if SN == 'COMBATBASETACDPS':
                                            Result = EquSng(DecSng(CalcStat("CombatBaseTacDPSRaw",L)))
                                        elif SN == 'COMBATBASETACDPSBASE':
                                            Result = CalcStat("ProgBDamage",L)
                                        elif SN == 'COMBATBASETACDPSBYLEVEL':
                                            Result = EquSng(CalcStat("CombatBaseTacDPSByLevelRaw",L))
                                    else:
                                        if L <= 50:
                                            Result = CalcStat("CombatBaseTacDPSBase",L)
                                        else:
                                            Result = CalcStat("CombatBaseTacDPSByLevelRaw",50)
                                else:
                                    if L <= 650:
                                        Result = StatLinInter("","CombatBasePhyDPSItemPntS","CombatBasePhyDPSItemBase","",L,N)
                                    else:
                                        Result = CalcStat("CombatBasePhyDPSRaw",650,N)
                            elif SN < 'CLASSBASEWILLL':
                                if SN < 'CLASSBASENCMRH':
                                    if SN > 'CLASSBASEMIGHTH':
                                        if SN == 'CLASSBASEMIGHTL':
                                            Result = RoundDbl(CalcStat("DirectRatingsOld",L,0.5))
                                        elif SN == 'CLASSBASEMIGHTM':
                                            Result = RoundDbl(CalcStat("DirectRatingsOld",L,1.0))
                                        elif SN == 'CLASSBASEMORALE':
                                            if L <= 95:
                                                Result = RoundDblDown(CalcStat("DirectHealth",L,10.0))
                                            else:
                                                Result = RoundDbl(CalcStat("DirectHealth",L,10.0))
                                    elif SN < 'CLASSBASEMIGHTH':
                                        if SN == 'CLASSBASEICMRM':
                                            Result = EquSng(0.175)
                                        elif SN == 'CLASSBASEICPR':
                                            Result = EquSng(StatLinInter("PntMPClassBaseICPR","ClassBasePowerRegenPntS","ProgBEnergy","AdjClassBasePowReg",L,N))
                                    else:
                                        Result = RoundDbl(CalcStat("DirectRatingsOld",L,1.5))
                                elif SN > 'CLASSBASENCMRH':
                                    if SN > 'CLASSBASEPOWER':
                                        if SN == 'CLASSBASEPOWERREGENPNTS':
                                            Result = ((1,20,50,60,65,75,85,95,100,105,115,120,130,140,141,150,151,160,161,170),(1,20,50,60,65,75,85,95,100,105,115,120,130,140,141,150,151,160,161,170))
                                        elif SN == 'CLASSBASEVITALITY':
                                            Result = RoundDbl(CalcStat("DirectHealth",L,1.5))
                                        elif SN == 'CLASSBASEWILLH':
                                            Result = RoundDbl(CalcStat("DirectRatingsOld",L,1.5))
                                    elif SN < 'CLASSBASEPOWER':
                                        if SN == 'CLASSBASENCMRL':
                                            Result = 1.0
                                        elif SN == 'CLASSBASENCMRM':
                                            Result = 1.0
                                        elif SN == 'CLASSBASENCPR':
                                            Result = EquSng(StatLinInter("PntMPClassBaseNCPR","ClassBasePowerRegenPntS","ProgBEnergy","AdjClassBasePowReg",L,N))
                                    else:
                                        if L <= 95:
                                            Result = RoundDblDown(CalcStat("DirectEnergy",L,10.0))
                                        else:
                                            Result = RoundDbl(CalcStat("DirectEnergy",L,10.0))
                                else:
                                    Result = 2.0
                            else:
                                Result = RoundDbl(CalcStat("DirectRatingsOld",L,0.5))
                        elif SN > 'COMBATBASETACDPSRAW':
                            if SN > 'COMBATDAMAGEMODHEALTHLOW':
                                if SN < 'COMBATDAMAGEMODNPCS':
                                    if SN > 'COMBATDAMAGEMODMPDMG':
                                        if SN == 'COMBATDAMAGEMODMPDMGADJ':
                                            if L == 150:
                                                Result = 0.82
                                            elif 151 <= L <= 160:
                                                Result = 0.78
                                            else:
                                                Result = 1.0
                                        elif SN == 'COMBATDAMAGEMODMPHEAL':
                                            Result = EquSng(StatLinInter("","TraitPntSVital","ProgBHealth","CombatDamageModMPHealAdj",L,N,2))
                                        elif SN == 'COMBATDAMAGEMODMPHEALADJ':
                                            if L == 150:
                                                Result = 0.71
                                            elif 151 <= L <= 160:
                                                Result = 0.64
                                            else:
                                                Result = 1.0
                                    elif SN < 'COMBATDAMAGEMODMPDMG':
                                        if SN == 'COMBATDAMAGEMODHEALTHLOWADJ':
                                            if L <= 1:
                                                Result = 0.144
                                            elif L <= 25:
                                                Result = 0.324
                                            elif L <= 50:
                                                Result = 0.576
                                            else:
                                                Result = 0.9
                                        elif SN == 'COMBATDAMAGEMODHEALTHMEDIUM':
                                            Result = EquSng(StatLinInter("","TraitPntSVital","ProgBHealth","CombatDamageModHealthMediumAdj",L,N))
                                        elif SN == 'COMBATDAMAGEMODHEALTHMEDIUMADJ':
                                            if L <= 1:
                                                Result = 0.36
                                            elif L <= 25:
                                                Result = 0.54
                                            elif L <= 50:
                                                Result = 0.72
                                            else:
                                                Result = 0.9
                                    else:
                                        Result = EquSng(StatLinInter("","TraitPntSVital","ProgBDamageNoImp","CombatDamageModMPDmgAdj",L,N,2))
                                elif SN > 'COMBATDAMAGEMODNPCS':
                                    if SN > 'COMBATINHEAL':
                                        if SN == 'COMMONMIT':
                                            Result = CalcStat("DmgTypeMit",L,N)
                                        elif SN == 'COMMONMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                        elif SN == 'CONSTSTATC':
                                            Result = CalcStat(C,1,L)
                                    elif SN < 'COMBATINHEAL':
                                        if SN == 'COMBATDAMAGEMODPETS':
                                            Result = EquSng(StatLinInter("","TraitPntSVital","ProgBDamageNoImp","CombatDamageModPetsAdj",L,N))
                                        elif SN == 'COMBATDAMAGEMODPETSADJ':
                                            if L <= 1:
                                                Result = 1.0
                                            elif L <= 25:
                                                Result = 0.4
                                            elif L <= 50:
                                                Result = 0.5
                                            elif L <= 60:
                                                Result = 0.6
                                            elif L <= 65:
                                                Result = 0.7
                                            elif L <= 75:
                                                Result = 0.8
                                            elif L <= 85:
                                                Result = 0.85
                                            elif L <= 95:
                                                Result = 0.9
                                            elif L <= 100:
                                                Result = 0.95
                                            else:
                                                Result = 1.0
                                        elif SN == 'COMBATDAMAGEMODPETSRND':
                                            Result = EquSng(StatLinInter("","TraitPntSVital","ProgBDamageNoImp","CombatDamageModPetsAdj",L,N,2))
                                    else:
                                        Result = CalcStat("InHeal",L,2.0)
                                else:
                                    Result = EquSng(StatLinInter("","TraitPntSVital","ProgBDamageNoImp","",L,N))
                            elif SN < 'COMBATDAMAGEMODHEALTHLOW':
                                if SN < 'COMBATBASETACHPSNOCLASS':
                                    if SN > 'COMBATBASETACHPSBYLEVELRAW':
                                        if SN == 'COMBATBASETACHPSITEMBASE':
                                            Result = CalcStat("CombatBaseTacHPSBase",L)-CalcStat("CombatBaseTacHPSByLevelRaw",L)
                                        elif SN == 'COMBATBASETACHPSITEMPNTS':
                                            Result = ((1,50,60,65,75,125,175,200,222,299,300,349,350,399,400,449,450,499,500,549,550,599,600,649),(1,50,60,65,75,85,95,100,105,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170))
                                        elif SN == 'COMBATBASETACHPSLVLTOILVL':
                                            Result = RoundDbl(LinInter(((1,75,100,101,104,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170),(1.0,75.0,200.0,201.3,214.3,222.0,300.0,349.0,350.0,399.0,400.0,449.0,450.0,499.0,500.0,549.0,550.0,599.0,600.0,649.0)),L))
                                    elif SN < 'COMBATBASETACHPSBYLEVELRAW':
                                        if SN == 'COMBATBASETACHPS':
                                            Result = EquSng(DecSng(CalcStat("CombatBaseTacHPSRaw",L)))
                                        elif SN == 'COMBATBASETACHPSBASE':
                                            if L <= 25:
                                                Result = (13*L+85)*(81-L)/3920.0
                                            elif L <= 50:
                                                Result = (13*L+85)*(75-L)/3500.0
                                            else:
                                                Result = 0.175*CalcStat("ProgBHealth",L)
                                        elif SN == 'COMBATBASETACHPSBYLEVEL':
                                            Result = EquSng(CalcStat("CombatBaseTacHPSByLevelRaw",L))
                                    else:
                                        if L <= 46:
                                            Result = CalcStat("CombatBaseTacHPSBase",L)
                                        else:
                                            Result = CalcStat("CombatBaseTacHPSByLevelRaw",46)
                                elif SN > 'COMBATBASETACHPSNOCLASS':
                                    if SN > 'COMBATDAMAGEMODCONVDMGADJ':
                                        if SN == 'COMBATDAMAGEMODDAMAGEITEM':
                                            Result = EquSng(StatLinInter("","ItemPntSVital","ProgBDamage","",L,N,2))
                                        elif SN == 'COMBATDAMAGEMODENERGY':
                                            Result = EquSng(StatLinInter("","TraitPntSVital","ProgBEnergy","",L,N,2))
                                        elif SN == 'COMBATDAMAGEMODHEALTHITEM':
                                            Result = EquSng(StatLinInter("","ItemPntSVital","ProgBHealth","",L,N,2))
                                    elif SN < 'COMBATDAMAGEMODCONVDMGADJ':
                                        if SN == 'COMBATBASETACHPSRAW':
                                            if L <= 49:
                                                Result = CalcStat("CombatBaseTacHPSItemBase",L)
                                            elif 50 <= L <= 55:
                                                Result = DataTableValue((0.5,0.5,0.5,0.5,0.5,0.5),L-49)
                                            elif L <= 649:
                                                Result = StatLinInter("","CombatBaseTacHPSItemPntS","CombatBaseTacHPSItemBase","",L,N)
                                            else:
                                                Result = CalcStat("CombatBaseTacHPSRaw",649)
                                        elif SN == 'COMBATDAMAGEMOD':
                                            Result = EquSng(StatLinInter("","TraitPntSVital","ProgBDamageNoImp","",L,N,2))
                                        elif SN == 'COMBATDAMAGEMODCONVDMG':
                                            Result = EquSng(StatLinInter("","TraitPntSVital","ProgBDamageNoImp","CombatDamageModConvDmgAdj",L,N))
                                    else:
                                        if L <= 1:
                                            Result = 0.8
                                        elif L <= 25:
                                            Result = 0.9
                                        else:
                                            Result = 1.0
                                else:
                                    Result = EquSng(CalcStat("CombatBaseTacHPSByLevelRaw",L)+CalcStat("CombatBaseTacHPSRaw",CalcStat("CombatBaseTacHPSLvlToILvl",L)))
                            else:
                                Result = EquSng(StatLinInter("","TraitPntSVital","ProgBHealth","CombatDamageModHealthLowAdj",L,N))
                        else:
                            if L <= 46:
                                Result = CalcStat("CombatBaseTacDPSRaw",47)
                            elif 47 <= L <= 51:
                                Result = DataTableValue((0.5,0.6,0.7,0.8,1.0),L-46)
                            elif L <= 649:
                                Result = StatLinInter("","CombatBaseTacDPSItemPntS","CombatBaseTacDPSItemBase","",L,N)
                            else:
                                Result = CalcStat("CombatBaseTacDPSRaw",649)
                    elif SN < 'CLASSBASEICMRL':
                        if SN < 'CHAMPIONCDMIGHTTOPHYMIT':
                            if SN > 'CHAMPIONCDBASENCPR':
                                if SN < 'CHAMPIONCDFATETOICPR':
                                    if SN > 'CHAMPIONCDCALCTYPECOMPHYMIT':
                                        if SN == 'CHAMPIONCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'CHAMPIONCDCALCTYPETACMIT':
                                            Result = 27
                                        elif SN == 'CHAMPIONCDCANBLOCK':
                                            if 6 <= L:
                                                Result = 1
                                    elif SN < 'CHAMPIONCDCALCTYPECOMPHYMIT':
                                        if SN == 'CHAMPIONCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                        elif SN == 'CHAMPIONCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                        elif SN == 'CHAMPIONCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillL",L)
                                    else:
                                        Result = 14
                                elif SN > 'CHAMPIONCDFATETOICPR':
                                    if SN > 'CHAMPIONCDMIGHTTOCRITHIT':
                                        if SN == 'CHAMPIONCDMIGHTTOOUTHEAL':
                                            Result = 3.0
                                        elif SN == 'CHAMPIONCDMIGHTTOPARRY':
                                            Result = 3.0
                                        elif SN == 'CHAMPIONCDMIGHTTOPHYMAS':
                                            Result = 3.0
                                    elif SN < 'CHAMPIONCDMIGHTTOCRITHIT':
                                        if SN == 'CHAMPIONCDFATETONCPR':
                                            Result = 0.15
                                        elif SN == 'CHAMPIONCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'CHAMPIONCDHASPOWER':
                                            Result = 1
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 0.015
                            elif SN < 'CHAMPIONCDBASENCPR':
                                if SN < 'CHAMPIONCDARMOURTYPE':
                                    if SN > 'CHAMPIONCDAGILITYTOPHYMAS':
                                        if SN == 'CHAMPIONCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'CHAMPIONCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                        elif SN == 'CHAMPIONCDARMOURTOTACMIT':
                                            Result = 0.2
                                    elif SN < 'CHAMPIONCDAGILITYTOPHYMAS':
                                        if SN == 'CHAMPIONCDAGILITYTOOUTHEAL':
                                            Result = 2.0
                                        elif SN == 'CHAMPIONCDAGILITYTOPARRY':
                                            Result = 1.0
                                    else:
                                        Result = 2.0
                                elif SN > 'CHAMPIONCDARMOURTYPE':
                                    if SN > 'CHAMPIONCDBASEICPR':
                                        if SN == 'CHAMPIONCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightH",L)
                                        elif SN == 'CHAMPIONCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                        elif SN == 'CHAMPIONCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRH",L)
                                    elif SN < 'CHAMPIONCDBASEICPR':
                                        if SN == 'CHAMPIONCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityM",L)
                                        elif SN == 'CHAMPIONCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                        elif SN == 'CHAMPIONCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRH",L)
                                    else:
                                        Result = CalcStat("ClassBaseICPR",L)
                                else:
                                    Result = 3
                            else:
                                Result = CalcStat("ClassBaseNCPR",L)
                        elif SN > 'CHAMPIONCDMIGHTTOPHYMIT':
                            if SN > 'CHICKENCDCALCTYPECOMPHYMIT':
                                if SN < 'CHPFLURRYINCRCRITHIT':
                                    if SN > 'CHISELCRITHITH':
                                        if SN == 'CHISELCRITHITL':
                                            Result = EquSng(DecSng(CalcStat("DirectRatings",L,2726.0/1200.0)))
                                        elif SN == 'CHPCONTRBURNICPR':
                                            Result = CalcStat("ICPRT",L,0.4)
                                        elif SN == 'CHPFINESSEINCREASE':
                                            Result = CalcStat("FinesseT",L,CalcStat("Trait12345Choice",N)*0.4)
                                    elif SN < 'CHISELCRITHITH':
                                        if SN == 'CHICKENCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'CHICKENCDCALCTYPETACMIT':
                                            Result = 27
                                        elif SN == 'CHICKENCDHASPOWER':
                                            Result = 1
                                    else:
                                        Result = EquSng(DecSng(CalcStat("DirectRatings",L,4088.0/1200.0)))
                                elif SN > 'CHPFLURRYINCRCRITHIT':
                                    if SN > 'CLASSBASEAGILITYL':
                                        if SN == 'CLASSBASEAGILITYM':
                                            Result = RoundDbl(CalcStat("DirectRatingsOld",L,1.0))
                                        elif SN == 'CLASSBASEFATE':
                                            Result = RoundDbl(CalcStat("DirectEnergy",L,5.0))
                                        elif SN == 'CLASSBASEICMRH':
                                            Result = EquSng(0.2)
                                    elif SN < 'CLASSBASEAGILITYL':
                                        if SN == 'CHPMIGHTINCREASE':
                                            Result = CalcStat("MightT",L,CalcStat("Trait567810Choice",N)*0.4)
                                        elif SN == 'CHPSTALWBLADEVITALITY':
                                            Result = CalcStat("VitalityT",L,CalcStat("Trait567810Choice",N)*0.4)
                                        elif SN == 'CLASSBASEAGILITYH':
                                            Result = RoundDbl(CalcStat("DirectRatingsOld",L,1.5))
                                    else:
                                        Result = RoundDbl(CalcStat("DirectRatingsOld",L,0.5))
                                else:
                                    Result = CalcStat("CritHitT",L,2.4)
                            elif SN < 'CHICKENCDCALCTYPECOMPHYMIT':
                                if SN < 'CHAMPIONCDVITALITYTONCMR':
                                    if SN > 'CHAMPIONCDPHYMITTONONPHYMIT':
                                        if SN == 'CHAMPIONCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'CHAMPIONCDVITALITYTOICMR':
                                            Result = 0.012
                                        elif SN == 'CHAMPIONCDVITALITYTOMORALE':
                                            Result = 4.5
                                    elif SN < 'CHAMPIONCDPHYMITTONONPHYMIT':
                                        if SN == 'CHAMPIONCDMIGHTTOTACMIT':
                                            Result = 1.0
                                        elif SN == 'CHAMPIONCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'CHAMPIONCDVITALITYTONCMR':
                                    if SN > 'CHAMPIONCDWILLTOPHYMIT':
                                        if SN == 'CHAMPIONCDWILLTORESIST':
                                            Result = 1.0
                                        elif SN == 'CHAMPIONCDWILLTOTACMIT':
                                            Result = 1.5
                                        elif SN == 'CHICKENCANBLOCK':
                                            Result = 1
                                    elif SN < 'CHAMPIONCDWILLTOPHYMIT':
                                        if SN == 'CHAMPIONCDWILLTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'CHAMPIONCDWILLTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'CHAMPIONCDWILLTOPHYMAS':
                                            Result = 1.0
                                    else:
                                        Result = 1.5
                                else:
                                    Result = 0.12
                            else:
                                Result = 14
                        else:
                            Result = 1.0
                    else:
                        Result = EquSng(0.15)
                else:
                    Result = 1.0
            elif SN < 'BRAWLERCDMIGHTTOPHYMAS':
                if SN < 'BEORNINGCDAGILITYTOCRITHIT':
                    if SN > 'AWARDILVLCC':
                        if SN < 'AWARDILVLGF':
                            if SN > 'AWARDILVLDG':
                                if SN < 'AWARDILVLFA':
                                    if SN > 'AWARDILVLEC':
                                        if SN == 'AWARDILVLED':
                                            if 116 <= L <= 120:
                                                Result = RoundDbl(LinFmod(1.0,350.0,370.0,116,120,L))
                                            else:
                                                Result = CalcStat("AwardILvlE",L)
                                        elif SN == 'AWARDILVLEE':
                                            if 116 <= L <= 119:
                                                Result = RoundDbl(LinFmod(1.0,350.0,366.0,116,120,L))
                                            elif L == 120:
                                                Result = CalcStat("AwardILvlE",120)+14
                                            else:
                                                Result = CalcStat("AwardILvlE",L)
                                        elif SN == 'AWARDILVLF':
                                            if L <= 75:
                                                Result = 0
                                            elif L <= 84:
                                                Result = RoundDbl(LinFmod(1.0,78.0,118.0,76,84,L))
                                            elif L <= 85:
                                                Result = 0
                                            elif L <= 93:
                                                Result = RoundDbl(LinFmod(1.0,129.4,163.0,86,93,L))
                                            elif L <= 95:
                                                Result = 0
                                            elif L <= 100:
                                                Result = RoundDbl(LinFmod(1.0,175.0,198.4,95,100,L))
                                            elif L <= 104:
                                                Result = RoundDbl(LinFmod(1.0,201.0,213.0,101,104,L))
                                            elif L <= 105:
                                                Result = 220
                                            elif L <= 114:
                                                Result = RoundDbl(LinFmod(1.0,300.0,323.0,106,114,L))
                                            elif L <= 115:
                                                Result = 324
                                            elif L <= 119:
                                                Result = RoundDbl(LinFmod(1.0,349.6,368.4,116,120,L))
                                    elif SN < 'AWARDILVLEC':
                                        if SN == 'AWARDILVLE':
                                            if L <= 115:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 120:
                                                Result = 350
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLEA':
                                            if 116 <= L <= 119:
                                                Result = RoundDbl(LinFmod(1.0,350.0,378.0,116,120,L))
                                            elif L == 120:
                                                Result = CalcStat("AwardILvlE",120)+26
                                            else:
                                                Result = CalcStat("AwardILvlE",L)
                                        elif SN == 'AWARDILVLEB':
                                            if 116 <= L <= 119:
                                                Result = RoundDbl(LinFmod(1.0,350.0,390.0,116,120,L))
                                            elif L == 120:
                                                Result = CalcStat("AwardILvlE",120)+38
                                            else:
                                                Result = CalcStat("AwardILvlE",L)
                                    else:
                                        if 116 <= L <= 120:
                                            Result = RoundDbl(LinFmod(1.0,350.0,382.0,116,120,L))
                                        else:
                                            Result = CalcStat("AwardILvlE",L)
                                elif SN > 'AWARDILVLFA':
                                    if SN > 'AWARDILVLGB':
                                        if SN == 'AWARDILVLGC':
                                            if 121 <= L <= 130:
                                                Result = RoundDbl(LinFmod(1.0,400.4,408.3,121,130,L))
                                            else:
                                                Result = CalcStat("AwardILvlG",L)
                                        elif SN == 'AWARDILVLGD':
                                            if 121 <= L <= 130:
                                                Result = RoundDbl(LinFmod(1.0,400.4,426.4,121,130,L))
                                            else:
                                                Result = CalcStat("AwardILvlG",L)
                                        elif SN == 'AWARDILVLGE':
                                            if 121 <= L <= 130:
                                                Result = RoundDbl(LinFmod(1.0,400.4,434.4,121,130,L))
                                            else:
                                                Result = CalcStat("AwardILvlG",L)
                                    elif SN < 'AWARDILVLGB':
                                        if SN == 'AWARDILVLFB':
                                            if L <= 40:
                                                Result = RoundDbl(LinFmod(1.0,1.0,40.0,1,40,L))
                                            elif L <= 45:
                                                Result = RoundDbl(LinFmod(1.0,40.0,44.0,41,45,L))
                                            elif L <= 50:
                                                Result = RoundDbl(LinFmod(1.0,45.4,47.0,46,50,L))
                                            elif L <= 55:
                                                Result = RoundDbl(LinFmod(1.0,51.0,54.4,51,55,L))
                                            elif L <= 60:
                                                Result = RoundDbl(LinFmod(1.0,54.0,57.4,56,60,L))
                                            elif L <= 75:
                                                Result = RoundDbl(LinFmod(1.0,58.0,72.0,61,75,L))
                                            elif L <= 84:
                                                Result = CalcStat("AwardILvlF",L)
                                            elif L <= 85:
                                                Result = 122
                                            elif L <= 93:
                                                Result = CalcStat("AwardILvlF",L)
                                            elif L <= 95:
                                                Result = RoundDbl(LinFmod(1.0,168.0,174.0,94,95,L))
                                            elif L <= 119:
                                                Result = CalcStat("AwardILvlF",L)
                                            elif L <= 120:
                                                Result = 380
                                            elif L <= 125:
                                                Result = RoundDbl(LinFmod(1.0,400.0,416.0,121,125,L))
                                            elif L <= 129:
                                                Result = RoundDbl(LinFmod(1.0,418.0,430.0,126,129,L))
                                            elif L <= 130:
                                                Result = 432
                                            elif L <= 135:
                                                Result = RoundDbl(LinFmod(1.0,450.4,463.8,131,135,L))
                                            elif L <= 138:
                                                Result = RoundDbl(LinFmod(1.0,465.8,472.8,136,138,L))
                                            elif L <= 140:
                                                Result = 475
                                            elif L <= 150:
                                                Result = RoundDbl(LinFmod(1.0,500.4,526.4,141,150,L))
                                            elif L <= 160:
                                                Result = RoundDbl(LinFmod(1.0,550.4,558.4,151,160,L))
                                            else:
                                                Result = CalcStat("AwardILvlFB",160)
                                        elif SN == 'AWARDILVLG':
                                            if L <= 120:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 130:
                                                Result = 400
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLGA':
                                            if 121 <= L <= 130:
                                                Result = RoundDbl(LinFmod(1.0,400.4,412.4,121,130,L))
                                            else:
                                                Result = CalcStat("AwardILvlG",L)
                                    else:
                                        if 121 <= L <= 130:
                                            Result = RoundDbl(LinFmod(1.0,400.4,418.4,121,130,L))
                                        else:
                                            Result = CalcStat("AwardILvlG",L)
                                else:
                                    if L <= 9:
                                        Result = RoundDbl(LinFmod(1.0,0.5,4.5,1,9,L))
                                    elif L <= 19:
                                        Result = RoundDbl(LinFmod(1.0,6.0,15.0,10,19,L))
                                    elif L <= 23:
                                        Result = RoundDbl(LinFmod(1.0,15.5,17.0,20,23,L))
                                    elif L <= 49:
                                        Result = RoundDbl(LinFmod(1.0,18.0,43.0,24,49,L))
                                    elif L <= 65:
                                        Result = RoundDbl(LinFmod(1.0,43.0,58.0,50,65,L))
                                    elif L <= 75:
                                        Result = RoundDbl(LinFmod(1.0,60.0,69.0,66,75,L))
                                    elif L <= 84:
                                        Result = CalcStat("AwardILvlF",L)
                                    elif L <= 85:
                                        Result = 120
                                    elif L <= 93:
                                        Result = CalcStat("AwardILvlF",L)
                                    elif L <= 95:
                                        Result = RoundDbl(LinFmod(1.0,166.0,172.0,94,95,L))
                                    elif L <= 119:
                                        Result = CalcStat("AwardILvlF",L)
                                    elif L <= 120:
                                        Result = 368
                                    elif L <= 129:
                                        Result = RoundDbl(LinFmod(1.0,400.0,423.0,121,129,L))
                                    elif L <= 130:
                                        Result = 424
                                    elif L <= 135:
                                        Result = RoundDbl(LinFmod(1.0,450.0,462.0,131,135,L))
                                    elif L <= 139:
                                        Result = RoundDbl(LinFmod(1.0,463.0,472.0,136,139,L))
                                    elif L <= 140:
                                        Result = 473
                                    elif L <= 150:
                                        Result = RoundDbl(LinFmod(1.0,500.4,520.4,141,150,L))
                                    elif L <= 160:
                                        Result = RoundDbl(LinFmod(1.0,550.4,550.4,151,160,L))
                                    else:
                                        Result = CalcStat("AwardILvlFA",160)
                            elif SN < 'AWARDILVLDG':
                                if SN < 'AWARDILVLCJ':
                                    if SN > 'AWARDILVLCF':
                                        if SN == 'AWARDILVLCG':
                                            if L <= 140:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 150:
                                                Result = RoundDbl(LinFmod(1.0,500.4,520.4,141,150,L))
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLCH':
                                            if L <= 140:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 150:
                                                Result = RoundDbl(LinFmod(1.0,500.4,525.4,141,150,L))
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLCI':
                                            if L <= 140:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 150:
                                                Result = RoundDbl(LinFmod(1.0,500.4,530.4,141,150,L))
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                    elif SN < 'AWARDILVLCF':
                                        if SN == 'AWARDILVLCD':
                                            if L <= 8:
                                                Result = CalcStat("AwardILvlA",1)
                                            elif L <= 85:
                                                Result = CalcStat("AwardILvlA",L)-8
                                            elif L <= 100:
                                                Result = CalcStat("AwardILvlA",L)-4
                                            elif L <= 105:
                                                Result = CalcStat("AwardILvlA",L)+4
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLCE':
                                            if L <= 140:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 150:
                                                Result = RoundDbl(LinFmod(1.0,500.4,512.4,141,150,L))
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                    else:
                                        if L <= 140:
                                            Result = CalcStat("AwardILvlC",L)
                                        elif L <= 150:
                                            Result = RoundDbl(LinFmod(1.0,500.4,517.4,141,150,L))
                                        else:
                                            Result = CalcStat("AwardILvlA",L)
                                elif SN > 'AWARDILVLCJ':
                                    if SN > 'AWARDILVLDC':
                                        if SN == 'AWARDILVLDD':
                                            if 106 <= L <= 114:
                                                Result = RoundDbl(LinFmod(1.0,300.0,327.0,106,115,L))
                                            elif L == 115:
                                                Result = CalcStat("AwardILvlD",115)+30
                                            else:
                                                Result = CalcStat("AwardILvlD",L)
                                        elif SN == 'AWARDILVLDE':
                                            if 106 <= L <= 115:
                                                Result = RoundDbl(LinFmod(1.0,300.4,326.4,106,115,L))
                                            else:
                                                Result = CalcStat("AwardILvlD",L)
                                        elif SN == 'AWARDILVLDF':
                                            if 106 <= L <= 110:
                                                Result = CalcStat("AwardILvlDF",111)
                                            elif 111 <= L <= 115:
                                                Result = RoundDbl(LinFmod(1.0,299.5,320.5,106,115,L))
                                            else:
                                                Result = CalcStat("AwardILvlD",L)
                                    elif SN < 'AWARDILVLDC':
                                        if SN == 'AWARDILVLD':
                                            if L <= 105:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 115:
                                                Result = 300
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLDA':
                                            if 106 <= L <= 115:
                                                Result = RoundDbl(LinFmod(1.0,300.0,336.5,106,115,L))
                                            else:
                                                Result = CalcStat("AwardILvlD",L)
                                        elif SN == 'AWARDILVLDB':
                                            if 106 <= L <= 115:
                                                Result = RoundDbl(LinFmod(1.0,300.0,345.0,106,115,L))
                                            else:
                                                Result = CalcStat("AwardILvlD",L)
                                    else:
                                        if 106 <= L <= 110:
                                            Result = RoundDbl(LinFmod(1.0,300.0,320.0,106,115,L))
                                        elif 111 <= L <= 115:
                                            Result = CalcStat("AwardILvlDC",110)
                                        else:
                                            Result = CalcStat("AwardILvlD",L)
                                else:
                                    if L <= 140:
                                        Result = CalcStat("AwardILvlC",L)
                                    elif L <= 150:
                                        Result = RoundDbl(LinFmod(1.0,500.4,535.4,141,150,L))
                                    else:
                                        Result = CalcStat("AwardILvlA",L)
                            else:
                                if 106 <= L <= 114:
                                    Result = RoundDbl(LinFmod(1.0,300.0,336.0,106,115,L))
                                elif L == 115:
                                    Result = CalcStat("AwardILvlD",115)+40
                                else:
                                    Result = CalcStat("AwardILvlD",L)
                        elif SN > 'AWARDILVLGF':
                            if SN > 'AXE2HARMOURREND':
                                if SN < 'BELERIANDMIT':
                                    if SN > 'BALANCEOFMANPARRY':
                                        if SN == 'BATTLELOREMAS':
                                            if L <= 105:
                                                Result = CalcStat("Mastery",L,2.5)
                                            elif L == 120 or L == 130:
                                                Result = CalcStat("MasteryT",L,1.6)
                                            else:
                                                Result = CalcStat("MasteryT",L,1.2)
                                        elif SN == 'BATTLELOREPHYMAS':
                                            Result = CalcStat("BattleLoreMas",L)
                                        elif SN == 'BATTLELORETACMAS':
                                            Result = CalcStat("BattleLoreMas",L)
                                    elif SN < 'BALANCEOFMANPARRY':
                                        if SN == 'AXEARMOURREND':
                                            Result = CalcStat("ArmourRend",L,-0.5)
                                        elif SN == 'BALANCEOFMANBLOCK':
                                            Result = CalcStat("BlockT",L,0.8)
                                        elif SN == 'BALANCEOFMANEVADE':
                                            Result = CalcStat("EvadeT",L,1.0)
                                    else:
                                        Result = CalcStat("ParryT",L,0.8)
                                elif SN > 'BELERIANDMIT':
                                    if SN > 'BEOFATE':
                                        if SN == 'BEOFERALPRESFATE':
                                            Result = CalcStat("FateT",L,1.0)
                                        elif SN == 'BEOFEWINNUMBERFATE':
                                            Result = -CalcStat("FateT",L,0.4)
                                        elif SN == 'BEOMIGHTOFTHEWILDMIGHT':
                                            Result = CalcStat("MightT",L,1.0)
                                    elif SN < 'BEOFATE':
                                        if SN == 'BELERIANDMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                        elif SN == 'BEOBEARFORMCRITDEF':
                                            Result = CalcStat("CritDefT",L,0.4)
                                        elif SN == 'BEOEMISSARYFATE':
                                            Result = CalcStat("FateT",L,1.0)
                                    else:
                                        Result = CalcStat("FateT",L,CalcStat("Trait12345Choice",N)*0.4)
                                else:
                                    Result = CalcStat("DmgTypeMit",L,N)
                            elif SN < 'AXE2HARMOURREND':
                                if SN < 'AWARDILVLJC':
                                    if SN > 'AWARDILVLIA':
                                        if SN == 'AWARDILVLJ':
                                            if L <= 130:
                                                Result = CalcStat("AwardILvlC",L)
                                            elif L <= 140:
                                                Result = RoundDbl(LinFmod(1.0,450.4,460.4,131,140,L))
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLJA':
                                            if 131 <= L <= 140:
                                                Result = RoundDbl(LinFmod(1.0,450.4,465.4,131,140,L))
                                            else:
                                                Result = CalcStat("AwardILvlJ",L)
                                        elif SN == 'AWARDILVLJB':
                                            if 131 <= L <= 140:
                                                Result = RoundDbl(LinFmod(1.0,450.4,470.4,131,140,L))
                                            else:
                                                Result = CalcStat("AwardILvlJ",L)
                                    elif SN < 'AWARDILVLIA':
                                        if SN == 'AWARDILVLH':
                                            if L <= 4:
                                                Result = CalcStat("AwardILvlA",1)
                                            elif L <= 50:
                                                Result = CalcStat("AwardILvlA",L-4)
                                            elif L <= 54:
                                                Result = CalcStat("AwardILvlA",51)
                                            elif L <= 75:
                                                Result = CalcStat("AwardILvlA",L-4)
                                            else:
                                                Result = L-4
                                        elif SN == 'AWARDILVLI':
                                            if L <= 44:
                                                Result = 1
                                            elif L <= 55:
                                                Result = 52
                                            elif L <= 75:
                                                Result = RoundDblDown((L-56)/5)*5+60
                                            elif L <= 85:
                                                Result = RoundDblDown((L-76)/5)*29+100
                                            elif L <= 95:
                                                Result = RoundDblDown((L-86)/5)*20+155
                                            elif L <= 100:
                                                Result = RoundDblDown((L-96)/4)*10+190
                                            elif L <= 105:
                                                Result = RoundDblDown((L-101)/4)*35+215
                                            elif L <= 110:
                                                Result = CalcStat("LvlToILvl",106)+15
                                            elif L <= 115:
                                                Result = CalcStat("LvlToILvl",115)
                                            elif L <= 119:
                                                Result = CalcStat("LvlToILvl",116)+15
                                            elif L <= 120:
                                                Result = CalcStat("LvlToILvl",120)
                                            elif L <= 125:
                                                Result = CalcStat("LvlToILvl",121)+15
                                            elif L <= 130:
                                                Result = CalcStat("LvlToILvl",130)
                                            elif L <= 135:
                                                Result = CalcStat("LvlToILvl",131)+15
                                            elif L <= 140:
                                                Result = CalcStat("LvlToILvl",140)
                                            elif L <= 145:
                                                Result = CalcStat("LvlToILvl",141)+15
                                            elif L <= 150:
                                                Result = CalcStat("LvlToILvl",150)
                                            elif L <= 155:
                                                Result = CalcStat("LvlToILvl",151)+15
                                            elif L <= 160:
                                                Result = CalcStat("LvlToILvl",160)
                                            else:
                                                Result = CalcStat("AwardILvlI",160)
                                    else:
                                        if L <= 44:
                                            Result = CalcStat("AwardILvlI",L)
                                        elif L <= 55:
                                            Result = RoundDblDown((L-45)/6)+51
                                        elif L <= 90:
                                            Result = CalcStat("AwardILvlI",L)
                                        elif L <= 104:
                                            Result = RoundDblDown((L-91)/5)*25+165
                                        elif L <= 105:
                                            Result = CalcStat("LvlToILvl",L)
                                        elif L <= 110:
                                            Result = CalcStat("LvlToILvl",106)+15
                                        elif L <= 115:
                                            Result = CalcStat("LvlToILvl",115)-20
                                        elif L <= 120:
                                            Result = CalcStat("LvlToILvl",116)+15
                                        elif L <= 125:
                                            Result = CalcStat("LvlToILvl",121)+15
                                        elif L <= 130:
                                            Result = CalcStat("LvlToILvl",130)-20
                                        elif L <= 135:
                                            Result = CalcStat("LvlToILvl",131)+15
                                        elif L <= 140:
                                            Result = CalcStat("LvlToILvl",140)-4
                                        elif L <= 150:
                                            Result = CalcStat("LvlToILvl",141)+15
                                        else:
                                            Result = CalcStat("AwardILvlIA",150)
                                elif SN > 'AWARDILVLJC':
                                    if SN > 'AWARDILVLM':
                                        if SN == 'AWARDILVLMA':
                                            if L <= 150:
                                                Result = CalcStat("AwardILvlM",L)
                                            elif L <= 160:
                                                Result = RoundDbl(LinFmod(1.0,550.4,560.4,151,160,L))
                                            else:
                                                Result = CalcStat("AwardILvlMA",160)
                                        elif SN == 'AWARDLVLCAP':
                                            Result = 160
                                        elif SN == 'AWARDLVLTOILVL':
                                            Result = CalcStat("AwardILvlC",L)
                                    elif SN < 'AWARDILVLM':
                                        if SN == 'AWARDILVLJD':
                                            if 131 <= L <= 140:
                                                Result = RoundDbl(LinFmod(1.0,450.4,480.4,131,140,L))
                                            else:
                                                Result = CalcStat("AwardILvlJ",L)
                                        elif SN == 'AWARDILVLK':
                                            Result = CalcStat("CombatBaseTacHPSLvlToILvl",L)
                                        elif SN == 'AWARDILVLL':
                                            if L <= 50:
                                                Result = CalcStat("AwardILvlB",L)
                                            elif L <= 54:
                                                Result = CalcStat("AwardILvlA",L)-3
                                            elif L <= 74:
                                                Result = CalcStat("AwardILvlA",L)-4
                                            elif L <= 75:
                                                Result = CalcStat("AwardILvlA",L)-5
                                            elif L <= 95:
                                                Result = CalcStat("AwardILvlA",L)-1
                                            elif L <= 115:
                                                Result = CalcStat("AwardILvlA",L)-2
                                            elif L <= 120:
                                                Result = CalcStat("AwardILvlA",L)
                                            elif L <= 130:
                                                Result = RoundDbl(LinFmod(1.0,397.0,400.0,121,130,L))
                                            elif L <= 134:
                                                Result = CalcStat("AwardILvlA",L)
                                            elif L <= 137:
                                                Result = DataTableValue((449,450,450),L-134)
                                            elif L <= 140:
                                                Result = CalcStat("AwardILvlL",L-3)
                                            elif L <= 145:
                                                Result = RoundDbl(LinFmod(1.0,495.4,500.4,141,145,L))
                                            elif L <= 150:
                                                Result = RoundDbl(LinFmod(1.0,500.5,502.0,146,150,L))
                                            elif L <= 154:
                                                Result = RoundDbl(LinFmod(1.0,545.4,549.4,151,154,L))
                                            elif L <= 157:
                                                Result = RoundDbl(LinFmod(1.0,549.0,550.0,155,157,L))
                                            elif L <= 160:
                                                Result = RoundDbl(LinFmod(1.0,549.0,550.0,158,160,L))
                                            else:
                                                Result = CalcStat("AwardILvlL",160)
                                    else:
                                        if L <= 140:
                                            Result = CalcStat("AwardILvlC",L)
                                        elif L <= 150:
                                            Result = CalcStat("AwardILvlC",L)-21
                                        elif L <= 160:
                                            Result = RoundDbl(LinFmod(1.0,550.4,565.4,151,160,L))
                                        else:
                                            Result = CalcStat("AwardILvlM",160)
                                else:
                                    if 131 <= L <= 140:
                                        Result = RoundDbl(LinFmod(1.0,450.4,475.4,131,140,L))
                                    else:
                                        Result = CalcStat("AwardILvlJ",L)
                            else:
                                Result = CalcStat("ArmourRend",L,-1.0)
                        else:
                            if 121 <= L <= 130:
                                Result = RoundDbl(LinFmod(1.0,400.4,440.4,121,130,L))
                            else:
                                Result = CalcStat("AwardILvlG",L)
                    elif SN < 'AWARDILVLCC':
                        if SN < 'ARMOUR':
                            if SN > 'ADJITEMRAT':
                                if SN < 'AGILITY':
                                    if SN > 'ADJTRAITMIT':
                                        if SN == 'ADJTRAITRAT':
                                            if 141 <= L <= 150:
                                                Result = 0.9
                                            elif 151 <= L <= 160:
                                                Result = 0.8
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJVIRTUEMAS':
                                            if L == 399:
                                                Result = 18.666/17.0
                                            elif L == 499:
                                                Result = 0.9
                                            elif 500 <= L <= 549:
                                                Result = 14.0/17.0
                                            elif L == 550:
                                                Result = 0.75
                                            elif L == 599:
                                                Result = 0.7
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJVIRTUEMORALE':
                                            if L == 50:
                                                Result = 2.0
                                            elif 60 <= L <= 80:
                                                Result = 1.5
                                            elif L == 499:
                                                Result = 0.9475
                                            else:
                                                Result = 1.0
                                    elif SN < 'ADJTRAITMIT':
                                        if SN == 'ADJTRAITHEALTH':
                                            if L <= 25:
                                                Result = 0.5
                                            elif L <= 50:
                                                Result = 0.6
                                            elif L <= 60:
                                                Result = 0.7
                                            elif L <= 65:
                                                Result = 0.8
                                            elif L <= 75:
                                                Result = 0.9
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJTRAITMAIN':
                                            if 141 <= L <= 150:
                                                Result = 0.9
                                            elif 151 <= L <= 160:
                                                Result = 0.85
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJTRAITMAS':
                                            if L == 141:
                                                Result = 0.9
                                            elif L == 150:
                                                Result = 14.0/17.0
                                            elif 151 <= L <= 160:
                                                Result = 0.78
                                            else:
                                                Result = 1.0
                                    else:
                                        if L == 141:
                                            Result = 0.78
                                        elif L == 150:
                                            Result = 0.7
                                        elif 151 <= L <= 160:
                                            Result = 0.65
                                        else:
                                            Result = 1.0
                                elif SN > 'AGILITY':
                                    if SN > 'ALIGNMENTNAME':
                                        if SN == 'ANCIENTDWARFMIT':
                                            Result = CalcStat("DmgTypeMit",L,N)
                                        elif SN == 'ANCIENTDWARFMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                        elif SN == 'ARMCATPROGB':
                                            if L == 1:
                                                Result = CalcStat("MitHeavyPRatPB",N)
                                            elif L == 2:
                                                Result = CalcStat("MitMediumPRatPB",N)
                                            elif L == 3:
                                                Result = CalcStat("MitLightPRatPB",N)
                                    elif SN < 'ALIGNMENTNAME':
                                        if SN == 'AGILITYC':
                                            Result = CalcStat("MainC",L,N)
                                        elif SN == 'AGILITYCI':
                                            Result = CalcStat("MainCI",L,N)
                                        elif SN == 'AGILITYT':
                                            Result = CalcStat("MainT",L,N)
                                    else:
                                        Result = TranslateValue((1,2,3),("Good","Neutral","Evil",""),L)
                                else:
                                    Result = CalcStat("Main",L,N)
                            elif SN < 'ADJITEMRAT':
                                if SN < 'ADJCREEPHEALTH':
                                    if SN > 'ACIDMITT':
                                        if SN == 'ADJCLASSBASEPOWREG':
                                            if L <= 1:
                                                Result = 1.5
                                            elif L <= 20:
                                                Result = 1.1
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJCREEPENERGY':
                                            if L == 500:
                                                Result = 0.9306
                                            elif L == 550:
                                                Result = 0.9306
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJCREEPEXTRA':
                                            if L == 500:
                                                Result = 0.93145
                                            elif L == 550:
                                                Result = 0.952
                                            else:
                                                Result = 1.0
                                    elif SN < 'ACIDMITT':
                                        if SN == '-VERSION':
                                            Result = "2.5.3f"
                                        elif SN == 'ACIDMIT':
                                            Result = CalcStat("DmgTypeMit",L,N)
                                    else:
                                        Result = CalcStat("DmgTypeMitT",L,N)
                                elif SN > 'ADJCREEPHEALTH':
                                    if SN > 'ADJITEMHEALTH':
                                        if SN == 'ADJITEMMAIN':
                                            if 499 <= L <= 549:
                                                Result = 0.9
                                            elif 550 <= L <= 599:
                                                Result = 0.85
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJITEMMAS':
                                            if L == 499:
                                                Result = 0.9
                                            elif 500 <= L <= 549:
                                                Result = 14.0/17.0
                                            elif 550 <= L <= 599:
                                                Result = 0.78
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJITEMMIT':
                                            if L == 499:
                                                Result = 0.78
                                            elif 500 <= L <= 549:
                                                Result = 0.7
                                            elif 550 <= L <= 599:
                                                Result = 0.65
                                            else:
                                                Result = 1.0
                                    elif SN < 'ADJITEMHEALTH':
                                        if SN == 'ADJCREEPMAIN':
                                            if L == 500:
                                                Result = 0.93
                                            elif L == 550:
                                                Result = 0.946
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJCREEPMIT':
                                            if L == 500:
                                                Result = 0.93
                                            elif L == 550:
                                                Result = 0.946
                                            else:
                                                Result = 1.0
                                        elif SN == 'ADJCREEPSTD':
                                            if L == 500:
                                                Result = 0.931
                                            elif L == 550:
                                                Result = 0.95
                                            else:
                                                Result = 1.0
                                    else:
                                        if L <= 25:
                                            Result = 0.5
                                        elif L <= 50:
                                            Result = 0.6
                                        elif L <= 60:
                                            Result = 0.7
                                        elif L <= 79:
                                            Result = 0.8
                                        elif L <= 80:
                                            Result = 0.9
                                        else:
                                            Result = 1.0
                                else:
                                    if L == 500:
                                        Result = 0.9306
                                    elif L == 550:
                                        Result = 0.9306
                                    else:
                                        Result = 1.0
                            else:
                                if 499 <= L <= 549:
                                    Result = 0.9
                                elif 550 <= L <= 599:
                                    Result = 0.8
                                else:
                                    Result = 1.0
                        elif SN > 'ARMOUR':
                            if SN > 'ARMQTYMP':
                                if SN < 'AWARDILVLAC':
                                    if SN > 'AUTOLVLTOILVL':
                                        if SN == 'AWARDILVLA':
                                            if L <= 75:
                                                Result = L
                                            elif L <= 94:
                                                Result = 5*L-304
                                            elif L <= 95:
                                                Result = 173
                                            elif L <= 100:
                                                Result = 5*L-304
                                            elif L <= 101:
                                                Result = 197
                                            elif L <= 104:
                                                Result = 4*L-206
                                            elif L <= 105:
                                                Result = 218
                                            elif L <= 110:
                                                Result = RoundDbl(LinFmod(1.0,295.0,303.8,106,110,L))
                                            elif L <= 115:
                                                Result = 304
                                            elif L <= 119:
                                                Result = RoundDbl(LinFmod(1.0,345.0,357.0,116,119,L))
                                            elif L <= 120:
                                                Result = 359
                                            elif L <= 130:
                                                Result = 395
                                            elif L <= 140:
                                                Result = RoundDbl(LinFmod(1.0,445.4,455.4,131,140,L))
                                            elif L <= 150:
                                                Result = RoundDbl(LinFmod(1.0,479.4,491.4,141,150,L))
                                            elif L <= 160:
                                                Result = RoundDbl(LinFmod(1.0,529.4,539.4,151,160,L))
                                            else:
                                                Result = CalcStat("AwardILvlA",160)
                                        elif SN == 'AWARDILVLAA':
                                            if L == 75:
                                                Result = CalcStat("AwardILvlA",L)+3
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLAB':
                                            if L == 75:
                                                Result = CalcStat("AwardILvlA",L)+1
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                    elif SN < 'AUTOLVLTOILVL':
                                        if SN == 'ARMQTYRAREMP':
                                            if 1 <= L <= 8:
                                                Result = DataTableValue((8580.0,8580.0,8910.0,8910.0,8712.0,8945.0,8910.0,7920.0),L)
                                        elif SN == 'ARMQTYUNCOMMP':
                                            if 1 <= L <= 8:
                                                Result = DataTableValue((7260.0,7260.0,8415.0,8415.0,8118.0,8469.0,8415.0,7425.0),L)
                                        elif SN == 'ARMTYPEMP':
                                            if 1 <= L <= 8:
                                                Result = DataTableValue((990.0,990.0,2200.0,3300.0,1650.0,2739.0,1320.0,3600.0),L)
                                    else:
                                        Result = CalcStat("AwardILvlCC",L)
                                elif SN > 'AWARDILVLAC':
                                    if SN > 'AWARDILVLBOLD':
                                        if SN == 'AWARDILVLC':
                                            if L <= 75:
                                                Result = CalcStat("AwardILvlB",L)
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLCA':
                                            if L <= 8:
                                                Result = CalcStat("AwardILvlA",1)
                                            elif L <= 85:
                                                Result = CalcStat("AwardILvlA",L)-8
                                            elif 96 <= L <= 100:
                                                Result = CalcStat("AwardILvlA",L)+4
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLCB':
                                            if L <= 10:
                                                Result = CalcStat("AwardILvlA",1)
                                            elif L <= 85:
                                                Result = CalcStat("AwardILvlA",L)-10
                                            elif 96 <= L <= 99:
                                                Result = CalcStat("AwardILvlA",L)+4
                                            elif L == 100:
                                                Result = CalcStat("AwardILvlA",L)+6
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                    elif SN < 'AWARDILVLBOLD':
                                        if SN == 'AWARDILVLAOLD':
                                            Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLB':
                                            if L <= 4:
                                                Result = CalcStat("AwardILvlA",1)
                                            elif L <= 50:
                                                Result = CalcStat("AwardILvlA",L-4)
                                            elif L <= 54:
                                                Result = CalcStat("AwardILvlA",51)
                                            elif L <= 75:
                                                Result = CalcStat("AwardILvlA",L-4)
                                            elif L <= 95:
                                                Result = CalcStat("AwardILvlA",L)+4
                                            else:
                                                Result = CalcStat("AwardILvlA",L)
                                        elif SN == 'AWARDILVLBA':
                                            Result = CalcStat("AwardILvlB",L)
                                    else:
                                        Result = CalcStat("AwardILvlB",L)
                                else:
                                    if L == 75:
                                        Result = CalcStat("AwardILvlA",L)+2
                                    else:
                                        Result = CalcStat("AwardILvlA",L)
                            elif SN < 'ARMQTYMP':
                                if SN < 'ARMOURPNTMP':
                                    if SN > 'ARMOURCILVLFILTER':
                                        if SN == 'ARMOURLOW':
                                            Result = RoundDblDown(StatLinInter("ArmourLowPntMP","ItemPntS","ArmourProgB","AdjItemMit",L,C,2),0)
                                        elif SN == 'ARMOURLOWPNTMP':
                                            Result = CalcStat("ArmTypeMP",ArmCodeIndex(C,2))/82500.0
                                        elif SN == 'ARMOURPENT':
                                            Result = EquSng(StatLinInter("PntMPArmourPenT","TraitPntS","MitMediumPRatPB","",L,N,2))
                                    elif SN < 'ARMOURCILVLFILTER':
                                        if SN == 'ARMOURC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("ArmourCI",CalcStat("ArmourCILvlFilter",L,N),N),2)
                                        elif SN == 'ARMOURCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPArmourC","ItemPntS","MitMediumPRatPB","AdjCreepMit",L,N))
                                    else:
                                        Result = TranslateValue((0.0,),(565,),N)
                                elif SN > 'ARMOURPNTMP':
                                    if SN > 'ARMOURT':
                                        if SN == 'ARMQTYCOMMMP':
                                            if 1 <= L <= 8:
                                                Result = DataTableValue((7260.0,7260.0,7920.0,7920.0,7524.0,7992.0,7920.0,6930.0),L)
                                        elif SN == 'ARMQTYEPICMP':
                                            if 1 <= L <= 8:
                                                Result = DataTableValue((9900.0,9900.0,9900.0,9900.0,9900.0,9960.0,9900.0,9900.0),L)
                                        elif SN == 'ARMQTYINCOMPMP':
                                            if 1 <= L <= 8:
                                                Result = DataTableValue((9240.0,9240.0,9405.0,9405.0,9306.0,9423.0,9405.0,9405.0),L)
                                    elif SN < 'ARMOURT':
                                        if SN == 'ARMOURPROGB':
                                            Result = CalcStat("ArmCatProgB",ArmCodeIndex(C,1),L)
                                        elif SN == 'ARMOURREND':
                                            Result = CalcStat("DmgTypeMit",L,N)
                                        elif SN == 'ARMOURRENDT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                    else:
                                        Result = EquSng(StatLinInter("PntMPArmourT","TraitPntS","MitMediumPRatPB","AdjTraitMit",L,N,2))
                                else:
                                    Result = (CalcStat("ArmTypeMP",ArmCodeIndex(C,2))/82500.0)*(CalcStat("ArmQtyMP",ArmCodeIndex(C,3),ArmCodeIndex(C,2))/3600.0)
                            else:
                                if L == 1:
                                    Result = CalcStat("ArmQtyCommMP",N)
                                elif L == 2:
                                    Result = CalcStat("ArmQtyUncomMP",N)
                                elif L == 3:
                                    Result = CalcStat("ArmQtyRareMP",N)
                                elif L == 4:
                                    Result = CalcStat("ArmQtyIncompMP",N)
                                elif L == 5:
                                    Result = CalcStat("ArmQtyEpicMP",N)
                        else:
                            Result = RoundDblDown(StatLinInter("ArmourPntMP","ItemPntS","ArmourProgB","AdjItemMit",L,C,2),0)
                    else:
                        Result = CalcStat("AwardILvlC",L)
                elif SN > 'BEORNINGCDAGILITYTOCRITHIT':
                    if SN > 'BLOCKPBONUS':
                        if SN < 'BRATSTANDARD':
                            if SN > 'BPEPRATPA':
                                if SN < 'BRATEXTRA':
                                    if SN > 'BPEPRATPCAPR':
                                        if SN == 'BPET':
                                            Result = EquSng(StatLinInter("PntMPBPE","TraitPntS","BPEPRatPB","AdjTraitRat",L,N,2))
                                        elif SN == 'BRATCRITMAGN':
                                            Result = CalcStat("BRatRounded",L,CalcStat("StdProgRatings",L,600.0))
                                        elif SN == 'BRATDEVHIT':
                                            Result = CalcStat("BRatRounded",L,CalcStat("StdProgRatings",L,400.0))
                                    elif SN < 'BPEPRATPCAPR':
                                        if SN == 'BPEPRATPB':
                                            Result = CalcStat("BRatStandard",L)
                                        elif SN == 'BPEPRATPC':
                                            Result = 0.5
                                        elif SN == 'BPEPRATPCAP':
                                            Result = 13.0
                                    else:
                                        Result = CalcStat("BPEPRatPB",L)*CalcStat("BPEPRatPC",L)
                                elif SN > 'BRATEXTRA':
                                    if SN > 'BRATMITMEDIUM':
                                        if SN == 'BRATOUTHEAL':
                                            Result = CalcStat("BRatRounded",L,CalcStat("StdProgRatings",L,450.0))
                                        elif SN == 'BRATPARTBPE':
                                            Result = CalcStat("BRatRounded",L,CalcStat("StdProgRatings",L,350.0))
                                        elif SN == 'BRATROUNDED':
                                            if L <= 50:
                                                Result = RoundDbl(N,0)
                                            elif L <= 105:
                                                Result = RoundDbl(N,-1)
                                            elif L <= 115:
                                                Result = RoundDbl(N,-2)
                                            elif L <= 130:
                                                Result = RoundDbl(N,-1)
                                            elif L <= 160:
                                                Result = RoundDbl(N,-2)
                                            else:
                                                Result = RoundDbl(N,0)
                                    elif SN < 'BRATMITMEDIUM':
                                        if SN == 'BRATMITBASE':
                                            Result = StatLinInter("","StdPntS","BRatStandard","",L,N,1)
                                        elif SN == 'BRATMITHEAVY':
                                            if L <= 1:
                                                Result = 200.0
                                            elif 50 <= L:
                                                Result = CalcStat("BRatRounded",L,CalcStat("BRatMitBase",L,1.0))
                                            else:
                                                Result = RoundDbl(LinFmod(1.0,CalcStat("BRatMitHeavy",1),CalcStat("BRatMitHeavy",50),1,50,L),0)
                                        elif SN == 'BRATMITLIGHT':
                                            if L <= 1:
                                                Result = 105.0
                                            elif 50 <= L:
                                                Result = CalcStat("BRatRounded",L,CalcStat("BRatMitBase",L,0.666))
                                            else:
                                                Result = RoundDbl(LinFmod(1.0,CalcStat("BRatMitLight",1),CalcStat("BRatMitLight",50),1,50,L),0)
                                    else:
                                        if L <= 1:
                                            Result = 144.0
                                        elif 50 <= L:
                                            Result = CalcStat("BRatRounded",L,CalcStat("BRatMitBase",L,0.833))
                                        else:
                                            Result = RoundDbl(LinFmod(1.0,CalcStat("BRatMitMedium",1),CalcStat("BRatMitMedium",50),1,50,L),0)
                                else:
                                    Result = CalcStat("BRatRounded",L,CalcStat("StdProgRatings",L,300.0))
                            elif SN < 'BPEPRATPA':
                                if SN < 'BLOCKPRATPCAPR':
                                    if SN > 'BLOCKPRATPA':
                                        if SN == 'BLOCKPRATPB':
                                            Result = CalcStat("BPEPRatPB",L)
                                        elif SN == 'BLOCKPRATPC':
                                            Result = CalcStat("BPEPRatPC",L)
                                        elif SN == 'BLOCKPRATPCAP':
                                            Result = CalcStat("BPEPRatPCap",L)
                                    elif SN < 'BLOCKPRATPA':
                                        if SN == 'BLOCKPPRAT':
                                            Result = CalcStat("BPEPPRat",L,N)
                                        elif SN == 'BLOCKPRATP':
                                            Result = CalcStat("BPEPRatP",L,N)
                                    else:
                                        Result = CalcStat("BPEPRatPA",L)
                                elif SN > 'BLOCKPRATPCAPR':
                                    if SN > 'BPECI':
                                        if SN == 'BPECILVLFILTER':
                                            Result = TranslateValue((0,),(565,),N)
                                        elif SN == 'BPEPPRAT':
                                            Result = CalcRatAB(CalcStat("BPEPRatPA",L),CalcStat("BPEPRatPB",L),CalcStat("BPEPRatPCapR",L),N)
                                        elif SN == 'BPEPRATP':
                                            Result = CalcPercAB(CalcStat("BPEPRatPA",L),CalcStat("BPEPRatPB",L),CalcStat("BPEPRatPCap",L),N)
                                    elif SN < 'BPECI':
                                        if SN == 'BLOCKT':
                                            Result = CalcStat("BPET",L,N)
                                        elif SN == 'BPE':
                                            Result = EquSng(StatLinInter("PntMPBPE","ItemPntS","BPEPRatPB","AdjItemRat",L,N,2))
                                        elif SN == 'BPEC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("BPECI",CalcStat("BPECILvlFilter",L,N),N),2)
                                    else:
                                        Result = RoundDblLotro(StatLinInter("PntMPBPEC","ItemPntS","BPEPRatPB","AdjCreepStd",L,N))
                                else:
                                    Result = CalcStat("BPEPRatPCapR",L)
                            else:
                                Result = 39.0
                        elif SN > 'BRATSTANDARD':
                            if SN > 'BRAWLERCDBASENCMR':
                                if SN < 'BRAWLERCDFATETOICPR':
                                    if SN > 'BRAWLERCDBASEWILL':
                                        if SN == 'BRAWLERCDCALCTYPECOMPHYMIT':
                                            Result = 14
                                        elif SN == 'BRAWLERCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'BRAWLERCDCALCTYPETACMIT':
                                            Result = 27
                                    elif SN < 'BRAWLERCDBASEWILL':
                                        if SN == 'BRAWLERCDBASENCPR':
                                            Result = CalcStat("ClassBaseNCPR",L)
                                        elif SN == 'BRAWLERCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                        elif SN == 'BRAWLERCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                    else:
                                        Result = CalcStat("ClassBaseWillL",L)
                                elif SN > 'BRAWLERCDFATETOICPR':
                                    if SN > 'BRAWLERCDMIGHTTOCRITHIT':
                                        if SN == 'BRAWLERCDMIGHTTOEVADE':
                                            Result = 1.0
                                        elif SN == 'BRAWLERCDMIGHTTOOUTHEAL':
                                            Result = 3.0
                                        elif SN == 'BRAWLERCDMIGHTTOPARRY':
                                            Result = 1.0
                                    elif SN < 'BRAWLERCDMIGHTTOCRITHIT':
                                        if SN == 'BRAWLERCDFATETONCPR':
                                            Result = 0.15
                                        elif SN == 'BRAWLERCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'BRAWLERCDHASPOWER':
                                            Result = 1
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 0.015
                            elif SN < 'BRAWLERCDBASENCMR':
                                if SN < 'BRAWLERCDARMOURTOTACMIT':
                                    if SN > 'BRAWLERCDAGILITYTOOUTHEAL':
                                        if SN == 'BRAWLERCDAGILITYTOPHYMAS':
                                            Result = 2.0
                                        elif SN == 'BRAWLERCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BRAWLERCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                    elif SN < 'BRAWLERCDAGILITYTOOUTHEAL':
                                        if SN == 'BRAWLERCDAGILITYTOCRITHIT':
                                            Result = 2.0
                                        elif SN == 'BRAWLERCDAGILITYTOEVADE':
                                            Result = 2.0
                                        elif SN == 'BRAWLERCDAGILITYTOFINESSE':
                                            Result = 1.0
                                    else:
                                        Result = 2.0
                                elif SN > 'BRAWLERCDARMOURTOTACMIT':
                                    if SN > 'BRAWLERCDBASEICMR':
                                        if SN == 'BRAWLERCDBASEICPR':
                                            Result = CalcStat("ClassBaseICPR",L)
                                        elif SN == 'BRAWLERCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightH",L)
                                        elif SN == 'BRAWLERCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                    elif SN < 'BRAWLERCDBASEICMR':
                                        if SN == 'BRAWLERCDARMOURTYPE':
                                            Result = 3
                                        elif SN == 'BRAWLERCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityM",L)
                                        elif SN == 'BRAWLERCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                    else:
                                        Result = CalcStat("ClassBaseICMRL",L)
                                else:
                                    Result = 0.2
                            else:
                                Result = CalcStat("ClassBaseNCMRL",L)
                        else:
                            Result = CalcStat("BRatRounded",L,CalcStat("StdProgRatings",L,200.0))
                    elif SN < 'BLOCKPBONUS':
                        if SN < 'BEORNINGCDMIGHTTOPHYMAS':
                            if SN > 'BEORNINGCDBASENCMR':
                                if SN < 'BEORNINGCDCANBLOCK':
                                    if SN > 'BEORNINGCDBASEWILL':
                                        if SN == 'BEORNINGCDCALCTYPECOMPHYMIT':
                                            Result = 14
                                        elif SN == 'BEORNINGCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'BEORNINGCDCALCTYPETACMIT':
                                            Result = 27
                                    elif SN < 'BEORNINGCDBASEWILL':
                                        if SN == 'BEORNINGCDBASENCPR':
                                            Result = CalcStat("ClassBaseNCPR",L)
                                        elif SN == 'BEORNINGCDBASEPOWER':
                                            Result = 10
                                        elif SN == 'BEORNINGCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                    else:
                                        Result = CalcStat("ClassBaseWillM",L)
                                elif SN > 'BEORNINGCDCANBLOCK':
                                    if SN > 'BEORNINGCDMIGHTTOCRITHIT':
                                        if SN == 'BEORNINGCDMIGHTTOEVADE':
                                            Result = 2.0
                                        elif SN == 'BEORNINGCDMIGHTTOOUTHEAL':
                                            Result = 3.0
                                        elif SN == 'BEORNINGCDMIGHTTOPARRY':
                                            Result = 1.0
                                    elif SN < 'BEORNINGCDMIGHTTOCRITHIT':
                                        if SN == 'BEORNINGCDFATETOICMR':
                                            Result = 0.1
                                        elif SN == 'BEORNINGCDFATETOMORALE':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDFATETONCMR':
                                            Result = 0.24
                                    else:
                                        Result = 1.0
                                else:
                                    if 6 <= L:
                                        Result = 1
                            elif SN < 'BEORNINGCDBASENCMR':
                                if SN < 'BEORNINGCDARMOURTOTACMIT':
                                    if SN > 'BEORNINGCDAGILITYTOOUTHEAL':
                                        if SN == 'BEORNINGCDAGILITYTOPHYMAS':
                                            Result = 2.0
                                        elif SN == 'BEORNINGCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                    elif SN < 'BEORNINGCDAGILITYTOOUTHEAL':
                                        if SN == 'BEORNINGCDAGILITYTOEVADE':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDAGILITYTOFINESSE':
                                            Result = 1.0
                                    else:
                                        Result = 2.0
                                elif SN > 'BEORNINGCDARMOURTOTACMIT':
                                    if SN > 'BEORNINGCDBASEICMR':
                                        if SN == 'BEORNINGCDBASEICPR':
                                            Result = CalcStat("ClassBaseICPR",L)
                                        elif SN == 'BEORNINGCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightM",L)
                                        elif SN == 'BEORNINGCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                    elif SN < 'BEORNINGCDBASEICMR':
                                        if SN == 'BEORNINGCDARMOURTYPE':
                                            Result = 3
                                        elif SN == 'BEORNINGCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityM",L)
                                        elif SN == 'BEORNINGCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                    else:
                                        Result = CalcStat("ClassBaseICMRM",L)
                                else:
                                    Result = 0.2
                            else:
                                Result = CalcStat("ClassBaseNCMRM",L)
                        elif SN > 'BEORNINGCDMIGHTTOPHYMAS':
                            if SN > 'BEORNINGRDPSVONEFATE':
                                if SN < 'BLACKARROWCANBLOCK':
                                    if SN > 'BEORNINGRDTRAITMIGHT':
                                        if SN == 'BEORNINGRDTRAITVITALITY':
                                            Result = CalcStat("BeoThickHideVitality",L)
                                        elif SN == 'BEOTHICKHIDEVITALITY':
                                            Result = CalcStat("VitalityT",L,1.0)
                                        elif SN == 'BEOVITALITYINCREASE':
                                            Result = CalcStat("VitalityT",L,CalcStat("Trait567810Choice",N)*0.4)
                                    elif SN < 'BEORNINGRDTRAITMIGHT':
                                        if SN == 'BEORNINGRDPSVONENAME':
                                            Result = "Emissary"
                                        elif SN == 'BEORNINGRDPSVTWONAME':
                                            Result = ""
                                        elif SN == 'BEORNINGRDTRAITFATE':
                                            Result = CalcStat("BeoFewinNumberFate",L)
                                    else:
                                        Result = CalcStat("BeoMightoftheWildMight",L)
                                elif SN > 'BLACKARROWCANBLOCK':
                                    if SN > 'BLACKARROWCDHASPOWER':
                                        if SN == 'BLOCK':
                                            Result = CalcStat("BPE",L,N)
                                        elif SN == 'BLOCKC':
                                            Result = CalcStat("BPEC",L,N)
                                        elif SN == 'BLOCKCI':
                                            Result = CalcStat("BPECI",L,N)
                                    elif SN < 'BLACKARROWCDHASPOWER':
                                        if SN == 'BLACKARROWCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                        elif SN == 'BLACKARROWCDCALCTYPENONPHYMIT':
                                            Result = 14
                                        elif SN == 'BLACKARROWCDCALCTYPETACMIT':
                                            Result = 27
                                    else:
                                        Result = 1
                                else:
                                    Result = 1
                            elif SN < 'BEORNINGRDPSVONEFATE':
                                if SN < 'BEORNINGCDVITALITYTOMORALE':
                                    if SN > 'BEORNINGCDPHYMITTOCOMPHYMIT':
                                        if SN == 'BEORNINGCDPHYMITTONONPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDVITALITYTOICMR':
                                            Result = 0.012
                                    elif SN < 'BEORNINGCDPHYMITTOCOMPHYMIT':
                                        if SN == 'BEORNINGCDMIGHTTOPHYMIT':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDMIGHTTOTACMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'BEORNINGCDVITALITYTOMORALE':
                                    if SN > 'BEORNINGCDWILLTOPHYMAS':
                                        if SN == 'BEORNINGCDWILLTOPHYMIT':
                                            Result = 1.5
                                        elif SN == 'BEORNINGCDWILLTORESIST':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDWILLTOTACMIT':
                                            Result = 1.5
                                    elif SN < 'BEORNINGCDWILLTOPHYMAS':
                                        if SN == 'BEORNINGCDVITALITYTONCMR':
                                            Result = 0.12
                                        elif SN == 'BEORNINGCDWILLTOFINESSE':
                                            Result = 1.0
                                        elif SN == 'BEORNINGCDWILLTOOUTHEAL':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 4.5
                            else:
                                Result = CalcStat("BeoEmissaryFate",L)
                        else:
                            Result = 3.0
                    else:
                        Result = CalcStat("BPEPBonus",L)
                else:
                    Result = 2.0
            else:
                Result = 3.0
        elif SN > 'CPTBLADECRITDEF':
            if SN > 'HIGHELFRDPSVTWONAME':
                if SN < 'LOREMASTERCDAGILITYTOCRITHIT':
                    if SN > 'HUNTERCDWILLTOOUTHEAL':
                        if SN < 'INSTRMORALE':
                            if SN > 'INDMGPPRAT':
                                if SN < 'INHEALPPRAT':
                                    if SN > 'INDMGPRATPC':
                                        if SN == 'INDMGPRATPCAP':
                                            Result = 400.0
                                        elif SN == 'INDMGPRATPCAPR':
                                            Result = CalcStat("InDmgPRatPB",L)*CalcStat("InDmgPRatPC",L)
                                        elif SN == 'INHEAL':
                                            Result = EquSng(StatLinInter("PntMPInHeal","ItemPntS","InHealPRatPB","AdjItemRat",L,N,2))
                                    elif SN < 'INDMGPRATPC':
                                        if SN == 'INDMGPRATP':
                                            Result = CalcPercAB(CalcStat("InDmgPRatPA",L),CalcStat("InDmgPRatPB",L),CalcStat("InDmgPRatPCap",L),N)
                                        elif SN == 'INDMGPRATPA':
                                            Result = 1200.0
                                        elif SN == 'INDMGPRATPB':
                                            Result = CalcStat("BRatStandard",L)
                                    else:
                                        Result = 0.5
                                elif SN > 'INHEALPPRAT':
                                    if SN > 'INHEALPRATPC':
                                        if SN == 'INHEALPRATPCAP':
                                            Result = 25.0
                                        elif SN == 'INHEALPRATPCAPR':
                                            Result = CalcStat("InHealPRatPB",L)*CalcStat("InHealPRatPC",L)
                                        elif SN == 'INHEALT':
                                            Result = EquSng(StatLinInter("PntMPInHeal","TraitPntS","InHealPRatPB","AdjTraitRat",L,N,2))
                                    elif SN < 'INHEALPRATPC':
                                        if SN == 'INHEALPRATP':
                                            Result = CalcPercAB(CalcStat("InHealPRatPA",L),CalcStat("InHealPRatPB",L),CalcStat("InHealPRatPCap",L),N)
                                        elif SN == 'INHEALPRATPA':
                                            Result = 75.0
                                        elif SN == 'INHEALPRATPB':
                                            Result = CalcStat("BRatStandard",L)
                                    else:
                                        Result = 0.5
                                else:
                                    Result = CalcRatAB(CalcStat("InHealPRatPA",L),CalcStat("InHealPRatPB",L),CalcStat("InHealPRatPCapR",L),N)
                            elif SN < 'INDMGPPRAT':
                                if SN < 'ICMRCILVLFILTER':
                                    if SN > 'HUNTERCDWILLTORESIST':
                                        if SN == 'ICMR':
                                            Result = EquSng(StatLinInter("PntMPICMR","ItemPntSVital","ProgBHealth","",L,N,3))
                                        elif SN == 'ICMRC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("ICMRCI",CalcStat("ICMRCILvlFilter",L,N),N),2)
                                        elif SN == 'ICMRCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPICMRC","ItemPntSVital","ProgBHealth","AdjCreepHealth",L,N))
                                    elif SN < 'HUNTERCDWILLTORESIST':
                                        if SN == 'HUNTERCDWILLTOPHYMAS':
                                            Result = 2.0
                                        elif SN == 'HUNTERCDWILLTOPHYMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'ICMRCILVLFILTER':
                                    if SN > 'ICPRC':
                                        if SN == 'ICPRCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPICPRC","ItemPntSVital","ProgBEnergy","AdjCreepEnergy",L,N))
                                        elif SN == 'ICPRCILVLFILTER':
                                            Result = TranslateValue((0,),(565,),N)
                                        elif SN == 'ICPRT':
                                            Result = EquSng(StatLinInter("PntMPICPR","TraitPntSVital","ProgBEnergy","",L,N))
                                    elif SN < 'ICPRC':
                                        if SN == 'ICMRDEBUFFT':
                                            Result = EquSng(StatLinInter("PntMPICMRDebuffT","TraitPntSVital","ProgBHealth","",L,N))
                                        elif SN == 'ICMRT':
                                            Result = EquSng(StatLinInter("PntMPICMR","TraitPntSVital","ProgBHealth","",L,N,3))
                                        elif SN == 'ICPR':
                                            Result = EquSng(StatLinInter("PntMPICPR","ItemPntSVital","ProgBEnergy","",L,N))
                                    else:
                                        Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("ICPRCI",CalcStat("ICPRCILvlFilter",L,N),N),2)
                                else:
                                    Result = TranslateValue((0,),(565,),N)
                            else:
                                Result = CalcRatAB(CalcStat("InDmgPRatPA",L),CalcStat("InDmgPRatPB",L),CalcStat("InDmgPRatPCapR",L),N)
                        elif SN > 'INSTRMORALE':
                            if SN > 'LI2WPNSOCKCRAFT':
                                if SN < 'LMANCIENTWISDOMWILL':
                                    if SN > 'LIGHTMIT':
                                        if SN == 'LIGHTMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                        elif SN == 'LIGHTNINGMIT':
                                            Result = CalcStat("DmgTypeMit",L,N)
                                        elif SN == 'LIGHTNINGMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                    elif SN < 'LIGHTMIT':
                                        if SN == 'LI2WPNSOCKHERALDIC':
                                            Result = RoundDblDown(LinInter(((1,52,999),(0.0,1.0,1.0)),L))
                                        elif SN == 'LI2WPNSOCKMASTERY':
                                            Result = RoundDblDown(LinInter(((1,49,50,75,200,234,370,999),(0.0,0.0,2.0,3.0,4.0,5.0,6.0,6.0)),L))
                                        elif SN == 'LI2WPNSOCKPOWER':
                                            Result = RoundDblDown(LinInter(((1,60,425,999),(0.0,1.0,2.0,2.0)),L))
                                    else:
                                        Result = CalcStat("DmgTypeMit",L,N)
                                elif SN > 'LMANCIENTWISDOMWILL':
                                    if SN > 'LMSWSTAFFBUGMORALE':
                                        if SN == 'LMSWSTAFFBUGPARRY':
                                            Result = EquSng(DecSng(CalcStat("DirectRatings",L,7493.0/1200.0)))
                                        elif SN == 'LOE':
                                            Result = 2*N
                                        elif SN == 'LOEPASSIVE':
                                            if 116 <= L <= 119:
                                                Result = 20*L-2300
                                            elif 120 <= L:
                                                Result = CalcStat("LoEPassive",119)
                                    elif SN < 'LMSWSTAFFBUGMORALE':
                                        if SN == 'LMHEARTYDIETMORALE':
                                            Result = CalcStat("Morale",L,CalcStat("LmHeartyDietMoraleChoice",N))
                                        elif SN == 'LMHEARTYDIETMORALECHOICE':
                                            if 1 <= L <= 6:
                                                Result = DataTableValue((0.4,1.0,1.6,2.4,3.2,3.2),L)
                                        elif SN == 'LMPREPFORWARTACMAS':
                                            Result = CalcStat("TacMasT",L,CalcStat("Trait12345Choice",N)*0.4)
                                    else:
                                        Result = RoundDblUp(CalcStat("DirectHealth",L,4580.1175/1200.0),0)
                                else:
                                    Result = RoundDblUp(CalcStat("DirectRatings",L,969.95/1200.0))
                            elif SN < 'LI2WPNSOCKCRAFT':
                                if SN < 'LI2CLISOCKCRAFT':
                                    if SN > 'ITEMPNTSVIRTUEMORALE':
                                        if SN == 'ITEMPNTSVITAL':
                                            Result = ((1,25,50,60,79,80,200,225,300,349,350,399,400,449,450,499,500,549,550,599,600,649),(1,25,50,60,75,76,100,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170))
                                        elif SN == 'L':
                                            Result = L
                                        elif SN == 'LEVELCAP':
                                            Result = 160
                                    elif SN < 'ITEMPNTSVIRTUEMORALE':
                                        if SN == 'INSTRPOWER':
                                            Result = RoundDblUp(CalcStat("DirectEnergy",L,20805.0/1200.0),0)
                                        elif SN == 'ITEMPNTS':
                                            Result = ((1,25,50,79,80,200,225,300,349,350,399,400,449,450,499,500,549,550,599),(1,25,50,75,76,100,105,106,115,116,120,121,130,131,140,141,150,151,160))
                                        elif SN == 'ITEMPNTSVIRTUEMASTERY':
                                            Result = ((0,1,25,50,79,80,200,225,300,349,399,400,449,450,499,500,549,550,599),(0,1,25,50,75,76,100,105,106,115,116,121,130,131,140,141,150,151,160))
                                    else:
                                        Result = ((0,1,2,50,80,200,225,300,349,350,399,400,449,450,499,500,549,550,599,600,649),(0,1,2,50,76,100,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170))
                                elif SN > 'LI2CLISOCKCRAFT':
                                    if SN > 'LI2ILVLCAP':
                                        if SN == 'LI2REFORGECOST':
                                            if L <= 150:
                                                Result = RoundDbl(CalcStat("Li2ReforgeCostSeg",L)*(L+9)*12.5)
                                            else:
                                                Result = CalcStat("Li2ReforgeCost",150)
                                        elif SN == 'LI2REFORGECOSTSEG':
                                            if L <= 0:
                                                Result = 0.0
                                            elif 1 <= L <= 12:
                                                Result = DataTableValue((1.0,1.2,1.4,1.7,2.1,2.5,3.0,3.6,4.3,5.1,6.4,7.5),L)
                                            elif L <= 22:
                                                Result = LinFmod(1.0,8.0,35.0,13,22,L)
                                            elif L <= 41:
                                                Result = LinFmod(1.0,35.7,48.3,23,41,L)
                                            elif L <= 43:
                                                Result = LinFmod(1.0,50.0,60.0,42,43,L)
                                            elif L <= 48:
                                                Result = RoundDbl(LinFmod(1.0,62.6,77.0,44,48,L),0)
                                            elif L <= 53:
                                                Result = RoundDbl(LinFmod(1.0,80.0,99.0,49,53,L),0)
                                            elif L <= 55:
                                                Result = LinFmod(1.0,103.5,109.0,54,55,L)
                                            elif L <= 61:
                                                Result = RoundDbl(LinFmod(1.0,113.6,145.0,56,61,L),0)
                                            elif L <= 120:
                                                Result = LinFmod(1.0,153.0,849.0,62,120,L)
                                            elif L <= 130:
                                                Result = LinFmod(1.0,855.0,909.0,121,130,L)
                                            else:
                                                Result = LinFmod(1.0,914.0,1009.0,131,150,L)
                                        elif SN == 'LI2REFORGEILVL':
                                            Result = RoundDbl(CalcRatAB(N+N,CalcStat("AwardILvlI",L),N,N))
                                    elif SN < 'LI2ILVLCAP':
                                        if SN == 'LI2CLISOCKHERALDIC':
                                            Result = RoundDblDown(LinInter(((1,52,999),(0.0,1.0,1.0)),L))
                                        elif SN == 'LI2CLISOCKMASTERY':
                                            Result = RoundDblDown(LinInter(((1,49,50,75,200,234,370,999),(0.0,0.0,2.0,3.0,4.0,5.0,6.0,6.0)),L))
                                        elif SN == 'LI2CLISOCKPOWER':
                                            Result = RoundDblDown(LinInter(((1,60,175,425,999),(0.0,1.0,2.0,3.0,3.0)),L))
                                    else:
                                        Result = 560
                                else:
                                    Result = RoundDblDown(LinInter(((1,50,330,999),(0.0,1.0,2.0,2.0)),L))
                            else:
                                Result = RoundDblDown(LinInter(((1,50,330,999),(0.0,1.0,2.0,2.0)),L))
                        else:
                            Result = RoundDblUp(CalcStat("DirectHealth",L,2783.646/1200.0),0)
                    elif SN < 'HUNTERCDWILLTOOUTHEAL':
                        if SN < 'HUNTERCDBASEAGILITY':
                            if SN > 'HOBHOBBITSTATUREMIGHT':
                                if SN < 'HUNTERCDAGILITYTOPARRY':
                                    if SN > 'HOPEMORALEP':
                                        if SN == 'HUNTERCDAGILITYTOCRITHIT':
                                            Result = 1.0
                                        elif SN == 'HUNTERCDAGILITYTOEVADE':
                                            Result = 2.0
                                        elif SN == 'HUNTERCDAGILITYTOOUTHEAL':
                                            Result = 3.0
                                    elif SN < 'HOPEMORALEP':
                                        if SN == 'HOBHOBBITTOUGHNVITALITY':
                                            Result = CalcStat("VitalityT",L,1.0)
                                        elif SN == 'HOBRAPIDRECOVERYNCMR':
                                            Result = CalcStat("NCMRT",L,0.6)
                                        elif SN == 'HOBSMALLSIZEMIGHT':
                                            Result = -CalcStat("MightT",L,0.4)
                                    else:
                                        if L <= 5:
                                            Result = DataTableValue((-0.99,-0.97,-0.95,-0.9,-0.85,-0.8,-0.65,-0.6,-0.5,-0.4,-0.3,-0.2,-0.15,-0.1,-0.05,0.0,0.01,0.02,0.03,0.04,0.05),L+16)
                                        else:
                                            Result = CalcStat("HopeMoraleP",5)
                                elif SN > 'HUNTERCDAGILITYTOPARRY':
                                    if SN > 'HUNTERCDARMOURTOCOMPHYMIT':
                                        if SN == 'HUNTERCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                        elif SN == 'HUNTERCDARMOURTOTACMIT':
                                            Result = 0.2
                                        elif SN == 'HUNTERCDARMOURTYPE':
                                            Result = 2
                                    elif SN < 'HUNTERCDARMOURTOCOMPHYMIT':
                                        if SN == 'HUNTERCDAGILITYTOPHYMAS':
                                            Result = 3.0
                                        elif SN == 'HUNTERCDAGILITYTOPHYMIT':
                                            Result = 1.0
                                        elif SN == 'HUNTERCDAGILITYTOTACMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 1.0
                            elif SN < 'HOBHOBBITSTATUREMIGHT':
                                if SN < 'HNTCAMPFIRENCPR':
                                    if SN > 'HIGHELFRDTRAITNCMR':
                                        if SN == 'HIGHELFRDTRAITWILL':
                                            Result = CalcStat("HElfSorrowUndyingWill",L)
                                        elif SN == 'HNTBREACHFINDERRNGMIT':
                                            Result = (-20.0)*L
                                        elif SN == 'HNTCAMPFIRENCMR':
                                            Result = CalcStat("NCMRT",L,2.0)
                                    elif SN < 'HIGHELFRDTRAITNCMR':
                                        if SN == 'HIGHELFRDTRAITFATE':
                                            Result = CalcStat("HElfFadingFirstbornFate",L)
                                        elif SN == 'HIGHELFRDTRAITMORALE':
                                            Result = CalcStat("HElfPeaceEldarMorale",L)
                                    else:
                                        Result = CalcStat("HElfPeaceEldarNCMR",L)
                                elif SN > 'HNTCAMPFIRENCPR':
                                    if SN > 'HOBBITRDPSVTWONAME':
                                        if SN == 'HOBBITRDTRAITMIGHT':
                                            Result = CalcStat("HobSmallSizeMight",L)
                                        elif SN == 'HOBBITRDTRAITNCMR':
                                            Result = CalcStat("HobRapidRecoveryNCMR",L)
                                        elif SN == 'HOBBITRDTRAITVITALITY':
                                            Result = CalcStat("HobHobbitToughnVitality",L)
                                    elif SN < 'HOBBITRDPSVTWONAME':
                                        if SN == 'HNTPURGEPOISONRESIST':
                                            Result = CalcStat("PoisonResistT",L,4.0)
                                        elif SN == 'HOBBITRDPSVONEMIGHT':
                                            Result = CalcStat("HobHobbitStatureMight",L)
                                        elif SN == 'HOBBITRDPSVONENAME':
                                            Result = "Hobbit-stature"
                                    else:
                                        Result = ""
                                else:
                                    Result = CalcStat("NCPRT",L,0.4)
                            else:
                                Result = CalcStat("MightT",L,1.0)
                        elif SN > 'HUNTERCDBASEAGILITY':
                            if SN > 'HUNTERCDFATETONCPR':
                                if SN < 'HUNTERCDPHYMITTOCOMPHYMIT':
                                    if SN > 'HUNTERCDMIGHTTOEVADE':
                                        if SN == 'HUNTERCDMIGHTTOFINESSE':
                                            Result = 1.5
                                        elif SN == 'HUNTERCDMIGHTTOOUTHEAL':
                                            Result = 2.0
                                        elif SN == 'HUNTERCDMIGHTTOPHYMAS':
                                            Result = 2.0
                                    elif SN < 'HUNTERCDMIGHTTOEVADE':
                                        if SN == 'HUNTERCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'HUNTERCDHASPOWER':
                                            Result = 1
                                        elif SN == 'HUNTERCDMIGHTTOCRITHIT':
                                            Result = 1.5
                                    else:
                                        Result = 1.0
                                elif SN > 'HUNTERCDPHYMITTOCOMPHYMIT':
                                    if SN > 'HUNTERCDVITALITYTOMORALE':
                                        if SN == 'HUNTERCDVITALITYTONCMR':
                                            Result = 0.12
                                        elif SN == 'HUNTERCDWILLTOCRITHIT':
                                            Result = 0.5
                                        elif SN == 'HUNTERCDWILLTOFINESSE':
                                            Result = 1.5
                                    elif SN < 'HUNTERCDVITALITYTOMORALE':
                                        if SN == 'HUNTERCDPHYMITTONONPHYMIT':
                                            Result = 1.0
                                        elif SN == 'HUNTERCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'HUNTERCDVITALITYTOICMR':
                                            Result = 0.012
                                    else:
                                        Result = 4.5
                                else:
                                    Result = 1.0
                            elif SN < 'HUNTERCDFATETONCPR':
                                if SN < 'HUNTERCDBASENCPR':
                                    if SN > 'HUNTERCDBASEICPR':
                                        if SN == 'HUNTERCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightM",L)
                                        elif SN == 'HUNTERCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                        elif SN == 'HUNTERCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRM",L)
                                    elif SN < 'HUNTERCDBASEICPR':
                                        if SN == 'HUNTERCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                        elif SN == 'HUNTERCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRM",L)
                                    else:
                                        Result = CalcStat("ClassBaseICPR",L)
                                elif SN > 'HUNTERCDBASENCPR':
                                    if SN > 'HUNTERCDCALCTYPECOMPHYMIT':
                                        if SN == 'HUNTERCDCALCTYPENONPHYMIT':
                                            Result = 13
                                        elif SN == 'HUNTERCDCALCTYPETACMIT':
                                            Result = 26
                                        elif SN == 'HUNTERCDFATETOICPR':
                                            Result = 0.015
                                    elif SN < 'HUNTERCDCALCTYPECOMPHYMIT':
                                        if SN == 'HUNTERCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                        elif SN == 'HUNTERCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                        elif SN == 'HUNTERCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillL",L)
                                    else:
                                        Result = 13
                                else:
                                    Result = CalcStat("ClassBaseNCPR",L)
                            else:
                                Result = 0.15
                        else:
                            Result = CalcStat("ClassBaseAgilityH",L)
                    else:
                        Result = 2.0
                elif SN > 'LOREMASTERCDAGILITYTOCRITHIT':
                    if SN > 'MANRDPSVTWONAME':
                        if SN < 'MARINERCDFATETOICPR':
                            if SN > 'MARINERCDARMOURTOTACMIT':
                                if SN < 'MARINERCDBASENCMR':
                                    if SN > 'MARINERCDBASEICMR':
                                        if SN == 'MARINERCDBASEICPR':
                                            Result = CalcStat("ClassBaseICPR",L)
                                        elif SN == 'MARINERCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightM",L)
                                        elif SN == 'MARINERCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                    elif SN < 'MARINERCDBASEICMR':
                                        if SN == 'MARINERCDARMOURTYPE':
                                            Result = 2
                                        elif SN == 'MARINERCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityM",L)
                                        elif SN == 'MARINERCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                    else:
                                        Result = CalcStat("ClassBaseICMRL",L)
                                elif SN > 'MARINERCDBASENCMR':
                                    if SN > 'MARINERCDBASEWILL':
                                        if SN == 'MARINERCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                        elif SN == 'MARINERCDCALCTYPENONPHYMIT':
                                            Result = 13
                                        elif SN == 'MARINERCDCALCTYPETACMIT':
                                            Result = 26
                                    elif SN < 'MARINERCDBASEWILL':
                                        if SN == 'MARINERCDBASENCPR':
                                            Result = CalcStat("ClassBaseNCPR",L)
                                        elif SN == 'MARINERCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                        elif SN == 'MARINERCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                    else:
                                        Result = CalcStat("ClassBaseWillM",L)
                                else:
                                    Result = CalcStat("ClassBaseNCMRL",L)
                            elif SN < 'MARINERCDARMOURTOTACMIT':
                                if SN < 'MARINERCDAGILITYTOCRITHIT':
                                    if SN > 'MANRDTRAITINHEALP':
                                        if SN == 'MANRDTRAITMIGHT':
                                            Result = CalcStat("ManStrongMenMight",L)
                                        elif SN == 'MANRDTRAITWILL':
                                            Result = CalcStat("ManDimMankindWill",L)
                                        elif SN == 'MANSTRONGMENMIGHT':
                                            Result = CalcStat("MightT",L,1.0)
                                    elif SN < 'MANRDTRAITINHEALP':
                                        if SN == 'MANRDPSVTWOPARRY':
                                            Result = CalcStat("BalanceOfManParry",L)
                                        elif SN == 'MANRDTRAITFATE':
                                            Result = CalcStat("ManGiftOfMenFate",L)
                                    else:
                                        Result = CalcStat("ManEasilyInspInHealP",L)
                                elif SN > 'MARINERCDAGILITYTOCRITHIT':
                                    if SN > 'MARINERCDAGILITYTOPHYMIT':
                                        if SN == 'MARINERCDAGILITYTOTACMIT':
                                            Result = 1.0
                                        elif SN == 'MARINERCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'MARINERCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                    elif SN < 'MARINERCDAGILITYTOPHYMIT':
                                        if SN == 'MARINERCDAGILITYTOOUTHEAL':
                                            Result = 3.0
                                        elif SN == 'MARINERCDAGILITYTOPARRY':
                                            Result = 3.0
                                        elif SN == 'MARINERCDAGILITYTOPHYMAS':
                                            Result = 3.0
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 1.0
                            else:
                                Result = 0.2
                        elif SN > 'MARINERCDFATETOICPR':
                            if SN > 'MARINERCDWILLTOFINESSE':
                                if SN < 'MASTERYCILVLFILTER':
                                    if SN > 'MARINERCDWILLTORESIST':
                                        if SN == 'MASTERY':
                                            Result = EquSng(StatLinInter("PntMPMastery","ItemPntS","OutDmgPRatPB","AdjItemMas",L,N,2))
                                        elif SN == 'MASTERYC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("MasteryCI",CalcStat("MasteryCILvlFilter",L,N),N),2)
                                        elif SN == 'MASTERYCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPMasteryC","ItemPntS","OutDmgPRatPB","AdjCreepExtra",L,N))
                                    elif SN < 'MARINERCDWILLTORESIST':
                                        if SN == 'MARINERCDWILLTOOUTHEAL':
                                            Result = 2.0
                                        elif SN == 'MARINERCDWILLTOPHYMAS':
                                            Result = 2.0
                                        elif SN == 'MARINERCDWILLTOPHYMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'MASTERYCILVLFILTER':
                                    if SN > 'MIGHT':
                                        if SN == 'MIGHTC':
                                            Result = CalcStat("MainC",L,N)
                                        elif SN == 'MIGHTCI':
                                            Result = CalcStat("MainCI",L,N)
                                        elif SN == 'MIGHTT':
                                            Result = CalcStat("MainT",L,N)
                                    elif SN < 'MIGHT':
                                        if SN == 'MASTERYOLD':
                                            Result = CalcStat("Mastery",L,N)
                                        elif SN == 'MASTERYT':
                                            Result = EquSng(StatLinInter("PntMPMastery","TraitPntS","OutDmgPRatPB","AdjTraitMas",L,N,2))
                                        elif SN == 'MATHOMLVLTOILVL':
                                            Result = CalcStat("AwardLvlToILvl",L)
                                    else:
                                        Result = CalcStat("Main",L,N)
                                else:
                                    Result = TranslateValue((0.0,),(565,),N)
                            elif SN < 'MARINERCDWILLTOFINESSE':
                                if SN < 'MARINERCDMIGHTTOPHYMAS':
                                    if SN > 'MARINERCDMIGHTTOCRITHIT':
                                        if SN == 'MARINERCDMIGHTTOFINESSE':
                                            Result = 1.5
                                        elif SN == 'MARINERCDMIGHTTOOUTHEAL':
                                            Result = 2.0
                                        elif SN == 'MARINERCDMIGHTTOPARRY':
                                            Result = 1.0
                                    elif SN < 'MARINERCDMIGHTTOCRITHIT':
                                        if SN == 'MARINERCDFATETONCPR':
                                            Result = 0.15
                                        elif SN == 'MARINERCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'MARINERCDHASPOWER':
                                            Result = 1
                                    else:
                                        Result = 1.5
                                elif SN > 'MARINERCDMIGHTTOPHYMAS':
                                    if SN > 'MARINERCDVITALITYTOICMR':
                                        if SN == 'MARINERCDVITALITYTOMORALE':
                                            Result = 4.5
                                        elif SN == 'MARINERCDVITALITYTONCMR':
                                            Result = 0.12
                                        elif SN == 'MARINERCDWILLTOCRITHIT':
                                            Result = 0.5
                                    elif SN < 'MARINERCDVITALITYTOICMR':
                                        if SN == 'MARINERCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'MARINERCDPHYMITTONONPHYMIT':
                                            Result = 1.0
                                        elif SN == 'MARINERCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                    else:
                                        Result = 0.012
                                else:
                                    Result = 2.0
                            else:
                                Result = 1.5
                        else:
                            Result = 0.015
                    elif SN < 'MANRDPSVTWONAME':
                        if SN < 'LOREMASTERCDPHYMITTONONPHYMIT':
                            if SN > 'LOREMASTERCDBASENCPR':
                                if SN < 'LOREMASTERCDFATETONCPR':
                                    if SN > 'LOREMASTERCDCALCTYPECOMPHYMIT':
                                        if SN == 'LOREMASTERCDCALCTYPENONPHYMIT':
                                            Result = 12
                                        elif SN == 'LOREMASTERCDCALCTYPETACMIT':
                                            Result = 25
                                        elif SN == 'LOREMASTERCDFATETOICPR':
                                            Result = 0.015
                                    elif SN < 'LOREMASTERCDCALCTYPECOMPHYMIT':
                                        if SN == 'LOREMASTERCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                        elif SN == 'LOREMASTERCDBASEVITALITY':
                                            Result = CalcStat("ClassBaseVitality",L)
                                        elif SN == 'LOREMASTERCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillH",L)
                                    else:
                                        Result = 12
                                elif SN > 'LOREMASTERCDFATETONCPR':
                                    if SN > 'LOREMASTERCDMIGHTTOFINESSE':
                                        if SN == 'LOREMASTERCDMIGHTTOPARRY':
                                            Result = 1.0
                                        elif SN == 'LOREMASTERCDMIGHTTOTACMAS':
                                            Result = 2.0
                                        elif SN == 'LOREMASTERCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                    elif SN < 'LOREMASTERCDMIGHTTOFINESSE':
                                        if SN == 'LOREMASTERCDFATETOPOWER':
                                            Result = 1.5
                                        elif SN == 'LOREMASTERCDHASPOWER':
                                            Result = 1
                                        elif SN == 'LOREMASTERCDMIGHTTOCRITHIT':
                                            Result = 1.5
                                    else:
                                        Result = 1.5
                                else:
                                    Result = 0.15
                            elif SN < 'LOREMASTERCDBASENCPR':
                                if SN < 'LOREMASTERCDARMOURTYPE':
                                    if SN > 'LOREMASTERCDAGILITYTOTACMAS':
                                        if SN == 'LOREMASTERCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'LOREMASTERCDARMOURTONONPHYMIT':
                                            Result = 0.2
                                        elif SN == 'LOREMASTERCDARMOURTOTACMIT':
                                            Result = 0.2
                                    elif SN < 'LOREMASTERCDAGILITYTOTACMAS':
                                        if SN == 'LOREMASTERCDAGILITYTOEVADE':
                                            Result = 1.0
                                        elif SN == 'LOREMASTERCDAGILITYTOFINESSE':
                                            Result = 1.0
                                    else:
                                        Result = 2.0
                                elif SN > 'LOREMASTERCDARMOURTYPE':
                                    if SN > 'LOREMASTERCDBASEICPR':
                                        if SN == 'LOREMASTERCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightM",L)
                                        elif SN == 'LOREMASTERCDBASEMORALE':
                                            Result = CalcStat("ClassBaseMorale",L)
                                        elif SN == 'LOREMASTERCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRL",L)
                                    elif SN < 'LOREMASTERCDBASEICPR':
                                        if SN == 'LOREMASTERCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityL",L)
                                        elif SN == 'LOREMASTERCDBASEFATE':
                                            Result = CalcStat("ClassBaseFate",L)
                                        elif SN == 'LOREMASTERCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRL",L)
                                    else:
                                        Result = CalcStat("ClassBaseICPR",L)
                                else:
                                    Result = 1
                            else:
                                Result = CalcStat("ClassBaseNCPR",L)
                        elif SN > 'LOREMASTERCDPHYMITTONONPHYMIT':
                            if SN > 'LVLEXPCOST':
                                if SN < 'MANDIMMANKINDWILL':
                                    if SN > 'MAINC':
                                        if SN == 'MAINCI':
                                            Result = RoundDblLotro(StatLinInter("PntMPMainC","ItemPntS","ProgBMain","AdjCreepMain",L,N))
                                        elif SN == 'MAINCILVLFILTER':
                                            Result = TranslateValue((0.0,),(565,),N)
                                        elif SN == 'MAINT':
                                            Result = RoundDblDown(StatLinInter("PntMPMain","TraitPntS","ProgBMain","AdjTraitMain",L,N,2),0)
                                    elif SN < 'MAINC':
                                        if SN == 'LVLEXPCOSTTOT':
                                            if L <= 0:
                                                Result = 0
                                            elif 1 <= L:
                                                Result = CalcStat("LvlExpCostTot",L-1)+CalcStat("LvlExpCost",L)
                                        elif SN == 'LVLTOILVL':
                                            Result = RoundDbl(LinInter(((1,25,50,75,76,100,105,106,115,116,120,121,130,131,140,141,150,151,160,161,170),(1.0,25.0,50.0,79.0,80.0,200.0,225.0,300.0,349.0,350.0,399.0,400.0,449.0,450.0,499.0,500.0,549.0,550.0,599.0,600.0,649.0)),L))
                                        elif SN == 'MAIN':
                                            Result = RoundDblDown(StatLinInter("PntMPMain","ItemPntS","ProgBMain","AdjItemMain",L,N,2),0)
                                    else:
                                        Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("MainCI",CalcStat("MainCILvlFilter",L,N),N),2)
                                elif SN > 'MANDIMMANKINDWILL':
                                    if SN > 'MANRDPSVONENAME':
                                        if SN == 'MANRDPSVONEWILL':
                                            Result = CalcStat("ManFourthAgeWill",L)
                                        elif SN == 'MANRDPSVTWOBLOCK':
                                            Result = CalcStat("BalanceOfManBlock",L)
                                        elif SN == 'MANRDPSVTWOEVADE':
                                            Result = CalcStat("BalanceOfManEvade",L)
                                    elif SN < 'MANRDPSVONENAME':
                                        if SN == 'MANEASILYINSPINHEALP':
                                            Result = 5.0
                                        elif SN == 'MANFOURTHAGEWILL':
                                            Result = CalcStat("WillT",L,1.0)
                                        elif SN == 'MANGIFTOFMENFATE':
                                            Result = CalcStat("FateT",L,1.0)
                                    else:
                                        Result = "Man of the Fourth Age"
                                else:
                                    Result = -CalcStat("WillT",L,0.4)
                            elif SN < 'LVLEXPCOST':
                                if SN < 'LOREMASTERCDWILLTOPHYMIT':
                                    if SN > 'LOREMASTERCDVITALITYTOMORALE':
                                        if SN == 'LOREMASTERCDVITALITYTONCMR':
                                            Result = 0.12
                                        elif SN == 'LOREMASTERCDWILLTOCRITHIT':
                                            Result = 1.0
                                        elif SN == 'LOREMASTERCDWILLTOEVADE':
                                            Result = 2.0
                                    elif SN < 'LOREMASTERCDVITALITYTOMORALE':
                                        if SN == 'LOREMASTERCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                        elif SN == 'LOREMASTERCDVITALITYTOICMR':
                                            Result = 0.012
                                    else:
                                        Result = 4.5
                                elif SN > 'LOREMASTERCDWILLTOPHYMIT':
                                    if SN > 'LVLBONUSMORRES':
                                        if SN == 'LVLBONUSPHYDMG':
                                            Result = EquSng(0.1)
                                        elif SN == 'LVLBONUSPOWRES':
                                            Result = CalcStat("SkillPowerCost",L,N)
                                        elif SN == 'LVLBONUSTACDMG':
                                            Result = EquSng(0.1)
                                    elif SN < 'LVLBONUSMORRES':
                                        if SN == 'LOREMASTERCDWILLTORESIST':
                                            Result = 1.0
                                        elif SN == 'LOREMASTERCDWILLTOTACMAS':
                                            Result = 3.0
                                        elif SN == 'LOREMASTERCDWILLTOTACMIT':
                                            Result = 1.0
                                    else:
                                        Result = EquSng(0.1)
                                else:
                                    Result = 1.0
                            else:
                                if L <= 1:
                                    Result = 0
                                elif L <= 5:
                                    Result = RoundDbl(12.5*L*L+12.5666666666667*L+24.8666666666667)
                                elif L <= 10:
                                    Result = RoundDbl(33.8*L*L-179.48*L+452.6)
                                elif L <= 15:
                                    Result = RoundDbl(55.05*L*L-583.77*L+2370.5)
                                elif L <= 20:
                                    Result = RoundDbl(76.2*L*L-1196.96*L+6809)
                                elif L <= 25:
                                    Result = RoundDbl(97.4*L*L-2023*L+14849.8)
                                elif L <= 30:
                                    Result = RoundDbl(118.7*L*L-3066.02 *L+27612.8)
                                elif L <= 35:
                                    Result = RoundDbl(139.95*L*L-4319.23*L+46084.1)
                                elif L <= 40:
                                    Result = RoundDbl(161.2*L*L-5785.04*L+71356.2)
                                elif L <= 45:
                                    Result = RoundDbl(182.5*L*L-7467.38*L+104569.8)
                                elif L <= 50:
                                    Result = RoundDbl(203.8*L*L-9363.48*L+146761.8)
                                elif L <= 55:
                                    Result = RoundDbl(225.05*L*L-11467.77*L+198851.3)
                                elif L <= 60:
                                    Result = RoundDbl(246.3*L*L-13784.46*L+261988)
                                elif 61 <= L <= 70:
                                    Result = RoundDbl(ExpFmod(CalcStat("LvlExpCost",60),61,5.071,L,3.485))
                                elif 71 <= L <= 75:
                                    Result = RoundDbl(ExpFmod(CalcStat("LvlExpCost",70),71,5.072,L,-0.95))
                                elif 76 <= L:
                                    Result = RoundDbl(ExpFmod(CalcStat("LvlExpCost",75),76,5,L,-0.5,0))
                        else:
                            Result = 1.0
                    else:
                        Result = "Balance of Man"
                else:
                    Result = 2.0
            elif SN < 'HIGHELFRDPSVTWONAME':
                if SN < 'ELFRDPSVTWONAME':
                    if SN > 'CRITHITPRATPCAP':
                        if SN < 'DMGTYPEMITT':
                            if SN > 'DEFILERCDCALCTYPETACMIT':
                                if SN < 'DEVHITPRATPCAPR':
                                    if SN > 'DEVHITPRATPA':
                                        if SN == 'DEVHITPRATPB':
                                            Result = CalcStat("BRatDevHit",L)
                                        elif SN == 'DEVHITPRATPC':
                                            Result = 0.5
                                        elif SN == 'DEVHITPRATPCAP':
                                            Result = 10.0
                                    elif SN < 'DEVHITPRATPA':
                                        if SN == 'DEFILERCDHASPOWER':
                                            Result = 1
                                        elif SN == 'DEVHITPPRAT':
                                            Result = CalcRatAB(CalcStat("DevHitPRatPA",L),CalcStat("DevHitPRatPB",L),CalcStat("DevHitPRatPCapR",L),N)
                                        elif SN == 'DEVHITPRATP':
                                            Result = CalcPercAB(CalcStat("DevHitPRatPA",L),CalcStat("DevHitPRatPB",L),CalcStat("DevHitPRatPCap",L),N)
                                    else:
                                        Result = 30.0
                                elif SN > 'DEVHITPRATPCAPR':
                                    if SN > 'DIRECTRATINGSOLD':
                                        if SN == 'DISEASERESIST':
                                            Result = CalcStat("ResistAdd",L,N)
                                        elif SN == 'DISEASERESISTT':
                                            Result = CalcStat("ResistAddT",L,N)
                                        elif SN == 'DMGTYPEMIT':
                                            Result = EquSng(StatLinInter("PntMPDmgTypeMit","ItemPntS","MitMediumPRatPB","AdjItemMit",L,N,2))
                                    elif SN < 'DIRECTRATINGSOLD':
                                        if SN == 'DIRECTENERGY':
                                            if L <= 95:
                                                Result = CalcStat("ProgBEnergy",L)*N
                                            else:
                                                Result = RoundDbl(CalcStat("ProgBEnergy",L),1)*N
                                        elif SN == 'DIRECTHEALTH':
                                            if L <= 95:
                                                Result = CalcStat("ProgBHealth",L)*N
                                            else:
                                                Result = RoundDbl(CalcStat("ProgBHealth",L),0)*N
                                        elif SN == 'DIRECTRATINGS':
                                            if L <= 95:
                                                Result = CalcStat("ProgBMain",L)*N
                                            else:
                                                Result = RoundDbl(CalcStat("ProgBMain",L),0)*N
                                    else:
                                        if L <= 95:
                                            Result = CalcStat("ProgBMainOld",L)*N
                                        else:
                                            Result = RoundDbl(CalcStat("ProgBMainOld",L),0)*N
                                else:
                                    Result = CalcStat("DevHitPRatPB",L)*CalcStat("DevHitPRatPC",L)
                            elif SN < 'DEFILERCDCALCTYPETACMIT':
                                if SN < 'CRITMAGNPRATPC':
                                    if SN > 'CRITMAGNPPRAT':
                                        if SN == 'CRITMAGNPRATP':
                                            Result = CalcPercAB(CalcStat("CritMagnPRatPA",L),CalcStat("CritMagnPRatPB",L),CalcStat("CritMagnPRatPCap",L),N)
                                        elif SN == 'CRITMAGNPRATPA':
                                            Result = 225.0
                                        elif SN == 'CRITMAGNPRATPB':
                                            Result = CalcStat("BRatCritMagn",L)
                                    elif SN < 'CRITMAGNPPRAT':
                                        if SN == 'CRITHITPRATPCAPR':
                                            Result = CalcStat("CritHitPRatPB",L)*CalcStat("CritHitPRatPC",L)
                                        elif SN == 'CRITHITT':
                                            Result = EquSng(StatLinInter("PntMPCritHit","TraitPntS","CritHitPRatPB","AdjTraitRat",L,N,2))
                                    else:
                                        Result = CalcRatAB(CalcStat("CritMagnPRatPA",L),CalcStat("CritMagnPRatPB",L),CalcStat("CritMagnPRatPCapR",L),N)
                                elif SN > 'CRITMAGNPRATPC':
                                    if SN > 'CRYRESISTT':
                                        if SN == 'DEFILERCANBLOCK':
                                            Result = 1
                                        elif SN == 'DEFILERCDCALCTYPECOMPHYMIT':
                                            Result = 13
                                        elif SN == 'DEFILERCDCALCTYPENONPHYMIT':
                                            Result = 14
                                    elif SN < 'CRYRESISTT':
                                        if SN == 'CRITMAGNPRATPCAP':
                                            Result = 75.0
                                        elif SN == 'CRITMAGNPRATPCAPR':
                                            Result = CalcStat("CritMagnPRatPB",L)*CalcStat("CritMagnPRatPC",L)
                                        elif SN == 'CRYRESIST':
                                            Result = CalcStat("ResistAdd",L,N)
                                    else:
                                        Result = CalcStat("ResistAddT",L,N)
                                else:
                                    Result = 0.5
                            else:
                                Result = 27
                        elif SN > 'DMGTYPEMITT':
                            if SN > 'DWARFRDTRAITPHYMITP':
                                if SN < 'DWARFUNWEARBATTLEICPR':
                                    if SN > 'DWARFSTURDINESSMIGHT':
                                        if SN == 'DWARFSTURDINESSPHYMITP':
                                            Result = 1.0
                                        elif SN == 'DWARFSTURDINESSVITALITY':
                                            Result = CalcStat("VitalityT",L,1.0)
                                        elif SN == 'DWARFUNWEARBATTLEICMR':
                                            Result = CalcStat("ICMRT",L,0.6)
                                    elif SN < 'DWARFSTURDINESSMIGHT':
                                        if SN == 'DWARFRDTRAITVITALITY':
                                            Result = CalcStat("DwarfSturdinessVitality",L)
                                        elif SN == 'DWARFSHIELDBRWLBLOCK':
                                            Result = CalcStat("BlockT",L,0.8)
                                        elif SN == 'DWARFSTOCKYAGILITY':
                                            Result = -CalcStat("AgilityT",L,0.4)
                                    else:
                                        Result = CalcStat("MightT",L,1.0)
                                elif SN > 'DWARFUNWEARBATTLEICPR':
                                    if SN > 'ELFFADINGFIRSTBORNFATE':
                                        if SN == 'ELFFRIENDOFMANFATE':
                                            Result = CalcStat("FateT",L,1.0)
                                        elif SN == 'ELFRDPSVONEFATE':
                                            Result = CalcStat("ElfFriendOfManFate",L)
                                        elif SN == 'ELFRDPSVONENAME':
                                            Result = "Friend Of Man"
                                    elif SN < 'ELFFADINGFIRSTBORNFATE':
                                        if SN == 'DWARFUNWEARBATTLENCMR':
                                            Result = -CalcStat("NCMRT",L,0.4)
                                        elif SN == 'DWARFUNWEARBATTLENCPR':
                                            Result = -CalcStat("NCPRT",L,0.4)
                                        elif SN == 'ELFAGILITYWOODSAGILITY':
                                            Result = CalcStat("AgilityT",L,1.0)
                                    else:
                                        Result = -CalcStat("FateT",L,0.4)
                                else:
                                    Result = CalcStat("ICPRT",L,0.6)
                            elif SN < 'DWARFRDTRAITPHYMITP':
                                if SN < 'DWARFRDPSVTWONAME':
                                    if SN > 'DWARFLOSTDWARFKDSFATE':
                                        if SN == 'DWARFRDPSVONEFATE':
                                            Result = CalcStat("DwarfFatefulDwarfFate",L)
                                        elif SN == 'DWARFRDPSVONENAME':
                                            Result = "Fateful Dwarf"
                                        elif SN == 'DWARFRDPSVTWOBLOCK':
                                            Result = CalcStat("DwarfShieldBrwlBlock",L)
                                    elif SN < 'DWARFLOSTDWARFKDSFATE':
                                        if SN == 'DWARFENDURVITALITY':
                                            Result = CalcStat("VitalityT",L,1.0)
                                        elif SN == 'DWARFFATEFULDWARFFATE':
                                            Result = CalcStat("FateT",L,1.0)
                                    else:
                                        Result = -CalcStat("FateT",L,0.4)
                                elif SN > 'DWARFRDPSVTWONAME':
                                    if SN > 'DWARFRDTRAITICPR':
                                        if SN == 'DWARFRDTRAITMIGHT':
                                            Result = CalcStat("DwarfSturdinessMight",L)
                                        elif SN == 'DWARFRDTRAITNCMR':
                                            Result = CalcStat("DwarfUnwearBattleNCMR",L)
                                        elif SN == 'DWARFRDTRAITNCPR':
                                            Result = CalcStat("DwarfUnwearBattleNCPR",L)
                                    elif SN < 'DWARFRDTRAITICPR':
                                        if SN == 'DWARFRDTRAITAGILITY':
                                            Result = CalcStat("DwarfStockyAgility",L)
                                        elif SN == 'DWARFRDTRAITFATE':
                                            Result = CalcStat("DwarfLostDwarfKdsFate",L)
                                        elif SN == 'DWARFRDTRAITICMR':
                                            Result = CalcStat("DwarfUnwearBattleICMR",L)
                                    else:
                                        Result = CalcStat("DwarfUnwearBattleICPR",L)
                                else:
                                    Result = "Shield Brawler"
                            else:
                                Result = CalcStat("DwarfSturdinessPhyMitP",L)
                        else:
                            Result = EquSng(StatLinInter("PntMPDmgTypeMitT","TraitPntS","MitMediumPRatPB","AdjTraitMit",L,N,2))
                    elif SN < 'CRITHITPRATPCAP':
                        if SN < 'CREEPBATPROMHEALTHP':
                            if SN > 'CPTSONGPHYMAS':
                                if SN < 'CREEPAUDACITYDMGP':
                                    if SN > 'CREEPAUDACITYCCDP':
                                        if SN == 'CREEPAUDACITYCOST':
                                            if 2 <= L:
                                                Result = CalcStat("CreepAudacityCostData",L)
                                        elif SN == 'CREEPAUDACITYCOSTBASE':
                                            if 1 <= L <= 2:
                                                Result = 2.0*L
                                            elif 3 <= L <= 9:
                                                Result = 2.0*L-1.0
                                            elif 10 <= L <= 15:
                                                Result = 3.0*L
                                            elif 16 <= L <= 25:
                                                Result = 6.0*L
                                            elif 26 <= L <= 29:
                                                Result = 9.0*L
                                            elif 30 <= L <= 36:
                                                Result = 300.0
                                        elif SN == 'CREEPAUDACITYCOSTDATA':
                                            Result = CalcStat("CreepAudacityCostBase",L)*25.0
                                    elif SN < 'CREEPAUDACITYCCDP':
                                        if SN == 'CPTSONGTACMAS':
                                            Result = CalcStat("TacMasT",L,1.2)
                                        elif SN == 'CPTSTANDALONEPHYMAS':
                                            Result = CalcStat("PhyMasT",L,1.2)
                                        elif SN == 'CPTSTANDALONETACMAS':
                                            Result = CalcStat("TacMasT",L,0.8)
                                    else:
                                        if 1 <= L <= 60:
                                            Result = EquSng(LinInter(((1,16,17,36,60),(0.5,0.5,0.4,0.4,0.4)),L))
                                elif SN > 'CREEPAUDACITYDMGP':
                                    if SN > 'CREEPAUDACITYRNGDMGP':
                                        if SN == 'CREEPAUDACITYRNGREDP':
                                            Result = CalcStat("CreepAudacityRedP",L)
                                        elif SN == 'CREEPAUDACITYTACDMGP':
                                            Result = CalcStat("CreepAudacityDmgP",L)
                                        elif SN == 'CREEPAUDACITYTACREDP':
                                            Result = CalcStat("CreepAudacityRedP",L)
                                    elif SN < 'CREEPAUDACITYRNGDMGP':
                                        if SN == 'CREEPAUDACITYMELDMGP':
                                            Result = CalcStat("CreepAudacityDmgP",L)
                                        elif SN == 'CREEPAUDACITYMELREDP':
                                            Result = CalcStat("CreepAudacityRedP",L)
                                        elif SN == 'CREEPAUDACITYREDP':
                                            if 1 <= L <= 60:
                                                Result = EquSng(LinInter(((1,10,36,41,60),(0.5,0.5,0.5,0.5,0.5)),L))
                                    else:
                                        Result = CalcStat("CreepAudacityDmgP",L)
                                else:
                                    if 1 <= L <= 60:
                                        Result = EquSng(LinInter(((1,10,36,41,60),(1.0,1.2,1.25,1.3,1.25)),L))
                            elif SN < 'CPTSONGPHYMAS':
                                if SN < 'CPTCRITDEF':
                                    if SN > 'CPTCOVFATE':
                                        if SN == 'CPTCOVMAIN':
                                            Result = CalcStat("MainT",L,0.4)
                                        elif SN == 'CPTCOVPHYMIT':
                                            Result = CalcStat("PhyMitT",L,2.4)
                                        elif SN == 'CPTCOVVITALITY':
                                            Result = CalcStat("VitalityT",L,0.4)
                                    elif SN < 'CPTCOVFATE':
                                        if SN == 'CPTBLADEPHYMAS':
                                            Result = CalcStat("PhyMasT",L,1.2)
                                        elif SN == 'CPTBLADETACMAS':
                                            Result = CalcStat("TacMasT",L,0.8)
                                    else:
                                        Result = CalcStat("FateT",L,0.4)
                                elif SN > 'CPTCRITDEF':
                                    if SN > 'CPTSHIELDCRITDEF':
                                        if SN == 'CPTSHIELDPHYMAS':
                                            Result = CalcStat("PhyMasT",L,0.8)
                                        elif SN == 'CPTSHIELDTACMAS':
                                            Result = CalcStat("TacMasT",L,0.8)
                                        elif SN == 'CPTSONGCRITDEF':
                                            Result = CalcStat("CritDefT",L,0.8)
                                    elif SN < 'CPTSHIELDCRITDEF':
                                        if SN == 'CPTIDOMEFATE':
                                            Result = CalcStat("FateT",L,0.4)
                                        elif SN == 'CPTIDOMEMAIN':
                                            Result = CalcStat("MainT",L,0.4)
                                        elif SN == 'CPTIDOMEVITALITY':
                                            Result = CalcStat("VitalityT",L,0.4)
                                    else:
                                        Result = CalcStat("CritDefT",L,1.2)
                                else:
                                    Result = CalcStat("CritDef",L,0.6)
                            else:
                                Result = CalcStat("PhyMasT",L,0.8)
                        elif SN > 'CREEPBATPROMHEALTHP':
                            if SN > 'CRITDEFPRATPA':
                                if SN < 'CRITHITCI':
                                    if SN > 'CRITDEFPRATPCAPR':
                                        if SN == 'CRITDEFT':
                                            Result = EquSng(StatLinInter("PntMPCritDef","TraitPntS","CritDefPRatPB","AdjTraitRat",L,N,2))
                                        elif SN == 'CRITHIT':
                                            Result = EquSng(StatLinInter("PntMPCritHit","ItemPntS","CritHitPRatPB","AdjItemRat",L,N,2))
                                        elif SN == 'CRITHITC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("CritHitCI",CalcStat("CritHitCILvlFilter",L,N),N),2)
                                    elif SN < 'CRITDEFPRATPCAPR':
                                        if SN == 'CRITDEFPRATPB':
                                            Result = CalcStat("BRatStandard",L)
                                        elif SN == 'CRITDEFPRATPC':
                                            Result = 0.5
                                        elif SN == 'CRITDEFPRATPCAP':
                                            Result = 80.0
                                    else:
                                        Result = CalcStat("CritDefPRatPB",L)*CalcStat("CritDefPRatPC",L)
                                elif SN > 'CRITHITCI':
                                    if SN > 'CRITHITPRATP':
                                        if SN == 'CRITHITPRATPA':
                                            Result = 75.0
                                        elif SN == 'CRITHITPRATPB':
                                            Result = CalcStat("BRatExtra",L)
                                        elif SN == 'CRITHITPRATPC':
                                            Result = 0.5
                                    elif SN < 'CRITHITPRATP':
                                        if SN == 'CRITHITCILVLFILTER':
                                            Result = TranslateValue((0.0,),(565,),N)
                                        elif SN == 'CRITHITOLD':
                                            Result = CalcStat("CritHit",L,N)
                                        elif SN == 'CRITHITPPRAT':
                                            Result = CalcRatAB(CalcStat("CritHitPRatPA",L),CalcStat("CritHitPRatPB",L),CalcStat("CritHitPRatPCapR",L),N)
                                    else:
                                        Result = CalcPercAB(CalcStat("CritHitPRatPA",L),CalcStat("CritHitPRatPB",L),CalcStat("CritHitPRatPCap",L),N)
                                else:
                                    Result = RoundDblLotro(StatLinInter("PntMPCritHitC","ItemPntS","CritHitPRatPB","AdjCreepExtra",L,N))
                            elif SN < 'CRITDEFPRATPA':
                                if SN < 'CREEPTRAITPNTS':
                                    if SN > 'CREEPBATPROMPOWERP':
                                        if SN == 'CREEPBATPROMRNGDMGP':
                                            if 1 <= L <= 15:
                                                Result = EquSng(LinInter(((1,5,10,15),(0.03,0.05,0.07,0.08)),L))
                                        elif SN == 'CREEPBATPROMTACDMGP':
                                            if 1 <= L <= 15:
                                                Result = EquSng(LinInter(((1,5,10,15),(0.03,0.05,0.07,0.075)),L))
                                        elif SN == 'CREEPILVLCURR':
                                            Result = 565
                                    elif SN < 'CREEPBATPROMPOWERP':
                                        if SN == 'CREEPBATPROMMELDMGP':
                                            if 1 <= L <= 15:
                                                Result = EquSng(LinInter(((1,5,10,15),(0.03,0.05,0.07,0.075)),L))
                                        elif SN == 'CREEPBATPROMOUTHEALP':
                                            if 1 <= L <= 15:
                                                Result = EquSng(LinInter(((1,5,10,15),(0.05,0.1,0.15,0.2)),L))
                                    else:
                                        if 1 <= L <= 15:
                                            Result = EquSng(LinInter(((1,5,10,15),(1.1,1.15,1.18,1.2)),L))
                                elif SN > 'CREEPTRAITPNTS':
                                    if SN > 'CRITDEFCI':
                                        if SN == 'CRITDEFCILVLFILTER':
                                            Result = TranslateValue((0.0,),(565,),N)
                                        elif SN == 'CRITDEFPPRAT':
                                            Result = CalcRatAB(CalcStat("CritDefPRatPA",L),CalcStat("CritDefPRatPB",L),CalcStat("CritDefPRatPCapR",L),N)
                                        elif SN == 'CRITDEFPRATP':
                                            Result = CalcPercAB(CalcStat("CritDefPRatPA",L),CalcStat("CritDefPRatPB",L),CalcStat("CritDefPRatPCap",L),N)
                                    elif SN < 'CRITDEFCI':
                                        if SN == 'CREEPTRAITPROGB':
                                            Result = LinFmod(1.0,0.01,1.0,1,160,L)
                                        elif SN == 'CRITDEF':
                                            Result = EquSng(StatLinInter("PntMPCritDef","ItemPntS","CritDefPRatPB","AdjItemRat",L,N,2))
                                        elif SN == 'CRITDEFC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("CritDefCI",CalcStat("CritDefCILvlFilter",L,N),N),2)
                                    else:
                                        Result = RoundDblLotro(StatLinInter("PntMPCritDefC","ItemPntS","CritDefPRatPB","AdjCreepStd",L,N))
                                else:
                                    Result = ((1,160),(1,160))
                            else:
                                Result = 240.0
                        else:
                            if 1 <= L <= 15:
                                Result = EquSng(LinInter(((1,5,10,15),(1.1,1.15,1.18,1.2)),L))
                    else:
                        Result = 25.0
                elif SN > 'ELFRDPSVTWONAME':
                    if SN > 'FROSTMITT':
                        if SN < 'GUARDIANCDCALCTYPETACMIT':
                            if SN > 'GUARDIANCDARMOURTONONPHYMIT':
                                if SN < 'GUARDIANCDBASEMORALE':
                                    if SN > 'GUARDIANCDBASEFATE':
                                        if SN == 'GUARDIANCDBASEICMR':
                                            Result = CalcStat("ClassBaseICMRH",L)
                                        elif SN == 'GUARDIANCDBASEICPR':
                                            Result = CalcStat("ClassBaseICPR",L)
                                        elif SN == 'GUARDIANCDBASEMIGHT':
                                            Result = CalcStat("ClassBaseMightH",L)
                                    elif SN < 'GUARDIANCDBASEFATE':
                                        if SN == 'GUARDIANCDARMOURTOTACMIT':
                                            Result = 0.2
                                        elif SN == 'GUARDIANCDARMOURTYPE':
                                            Result = 3
                                        elif SN == 'GUARDIANCDBASEAGILITY':
                                            Result = CalcStat("ClassBaseAgilityM",L)
                                    else:
                                        Result = CalcStat("ClassBaseFate",L)
                                elif SN > 'GUARDIANCDBASEMORALE':
                                    if SN > 'GUARDIANCDBASEVITALITY':
                                        if SN == 'GUARDIANCDBASEWILL':
                                            Result = CalcStat("ClassBaseWillL",L)
                                        elif SN == 'GUARDIANCDCALCTYPECOMPHYMIT':
                                            Result = 14
                                        elif SN == 'GUARDIANCDCALCTYPENONPHYMIT':
                                            Result = 14
                                    elif SN < 'GUARDIANCDBASEVITALITY':
                                        if SN == 'GUARDIANCDBASENCMR':
                                            Result = CalcStat("ClassBaseNCMRH",L)
                                        elif SN == 'GUARDIANCDBASENCPR':
                                            Result = CalcStat("ClassBaseNCPR",L)
                                        elif SN == 'GUARDIANCDBASEPOWER':
                                            Result = CalcStat("ClassBasePower",L)
                                    else:
                                        Result = CalcStat("ClassBaseVitality",L)
                                else:
                                    Result = CalcStat("ClassBaseMorale",L)
                            elif SN < 'GUARDIANCDARMOURTONONPHYMIT':
                                if SN < 'GRDTENDERIZET5CRITHIT':
                                    if SN > 'GRDTENDERIZECRITHIT':
                                        if SN == 'GRDTENDERIZET2CRITHIT':
                                            Result = CalcStat("CritHitT",L,CalcStat("Trait12345Choice",N)*0.4)
                                        elif SN == 'GRDTENDERIZET3CRITHIT':
                                            Result = CalcStat("CritHitT",L,CalcStat("Trait357912Choice",N)*0.2)
                                        elif SN == 'GRDTENDERIZET4CRITHIT':
                                            Result = CalcStat("CritHitT",L,CalcStat("Trait47101316Choice",N)*0.2)
                                    elif SN < 'GRDTENDERIZECRITHIT':
                                        if SN == 'GRDCRITDEF':
                                            Result = CalcStat("CritDef",L)
                                        elif SN == 'GRDRELENTLASSFINESSE':
                                            Result = CalcStat("FinesseT",L,CalcStat("Trait12345Choice",N)*0.2)
                                    else:
                                        Result = CalcStat("CritHitT",L,CalcStat("Trait12345Choice",N)*0.2)
                                elif SN > 'GRDTENDERIZET5CRITHIT':
                                    if SN > 'GUARDIANCDAGILITYTOOUTHEAL':
                                        if SN == 'GUARDIANCDAGILITYTOPARRY':
                                            Result = 1.0
                                        elif SN == 'GUARDIANCDAGILITYTOPHYMAS':
                                            Result = 2.0
                                        elif SN == 'GUARDIANCDARMOURTOCOMPHYMIT':
                                            Result = 1.0
                                    elif SN < 'GUARDIANCDAGILITYTOOUTHEAL':
                                        if SN == 'GRDWARDTACTTACMIT':
                                            Result = CalcStat("TacMitT",L,CalcStat("Trait12345Choice",N)*0.2)
                                        elif SN == 'GUARDIANCDAGILITYTOCRITHIT':
                                            Result = 2.0
                                        elif SN == 'GUARDIANCDAGILITYTOFINESSE':
                                            Result = 1.0
                                    else:
                                        Result = 2.0
                                else:
                                    Result = CalcStat("CritHitT",L,CalcStat("Trait58121620Choice",N)*0.2)
                            else:
                                Result = 0.2
                        elif SN > 'GUARDIANCDCALCTYPETACMIT':
                            if SN > 'GUARDIANCDVITALITYTOICMR':
                                if SN < 'GUARDIANCDWILLTOTACMIT':
                                    if SN > 'GUARDIANCDWILLTOOUTHEAL':
                                        if SN == 'GUARDIANCDWILLTOPHYMAS':
                                            Result = 1.0
                                        elif SN == 'GUARDIANCDWILLTOPHYMIT':
                                            Result = 1.5
                                        elif SN == 'GUARDIANCDWILLTORESIST':
                                            Result = 1.0
                                    elif SN < 'GUARDIANCDWILLTOOUTHEAL':
                                        if SN == 'GUARDIANCDVITALITYTOMORALE':
                                            Result = 4.5
                                        elif SN == 'GUARDIANCDVITALITYTONCMR':
                                            Result = 0.12
                                        elif SN == 'GUARDIANCDWILLTOFINESSE':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                elif SN > 'GUARDIANCDWILLTOTACMIT':
                                    if SN > 'HELFSORROWUNDYINGWILL':
                                        if SN == 'HELFTHOSEWHOREMAINWILL':
                                            Result = CalcStat("WillT",L,1.0)
                                        elif SN == 'HIGHELFRDPSVONENAME':
                                            Result = "Those Who Remain"
                                        elif SN == 'HIGHELFRDPSVONEWILL':
                                            Result = CalcStat("HElfThoseWhoRemainWill",L)
                                    elif SN < 'HELFSORROWUNDYINGWILL':
                                        if SN == 'HELFFADINGFIRSTBORNFATE':
                                            Result = -CalcStat("FateT",L,0.4)
                                        elif SN == 'HELFPEACEELDARMORALE':
                                            Result = CalcStat("MoraleT",L,1.0)
                                        elif SN == 'HELFPEACEELDARNCMR':
                                            Result = CalcStat("NCMRT",L,0.6)
                                    else:
                                        Result = -CalcStat("WillT",L,0.4)
                                else:
                                    Result = 1.5
                            elif SN < 'GUARDIANCDVITALITYTOICMR':
                                if SN < 'GUARDIANCDMIGHTTOOUTHEAL':
                                    if SN > 'GUARDIANCDFATETOPOWER':
                                        if SN == 'GUARDIANCDHASPOWER':
                                            Result = 1
                                        elif SN == 'GUARDIANCDMIGHTTOBLOCK':
                                            Result = 1.0
                                        elif SN == 'GUARDIANCDMIGHTTOCRITHIT':
                                            Result = 1.0
                                    elif SN < 'GUARDIANCDFATETOPOWER':
                                        if SN == 'GUARDIANCDCANBLOCK':
                                            Result = 1
                                        elif SN == 'GUARDIANCDFATETOICPR':
                                            Result = 0.015
                                        elif SN == 'GUARDIANCDFATETONCPR':
                                            Result = 0.15
                                    else:
                                        Result = 1.5
                                elif SN > 'GUARDIANCDMIGHTTOOUTHEAL':
                                    if SN > 'GUARDIANCDMIGHTTOTACMIT':
                                        if SN == 'GUARDIANCDPHYMITTOCOMPHYMIT':
                                            Result = 1.0
                                        elif SN == 'GUARDIANCDPHYMITTONONPHYMIT':
                                            Result = 1.0
                                        elif SN == 'GUARDIANCDTACMASTOOUTHEAL':
                                            Result = 1.0
                                    elif SN < 'GUARDIANCDMIGHTTOTACMIT':
                                        if SN == 'GUARDIANCDMIGHTTOPARRY':
                                            Result = 2.0
                                        elif SN == 'GUARDIANCDMIGHTTOPHYMAS':
                                            Result = 3.0
                                        elif SN == 'GUARDIANCDMIGHTTOPHYMIT':
                                            Result = 1.0
                                    else:
                                        Result = 1.0
                                else:
                                    Result = 3.0
                            else:
                                Result = 0.012
                        else:
                            Result = 27
                    elif SN < 'FROSTMITT':
                        if SN < 'FINESSEPPRAT':
                            if SN > 'EVADEPRATPC':
                                if SN < 'FEARRESIST':
                                    if SN > 'FATE':
                                        if SN == 'FATEC':
                                            Result = CalcStat("MainC",L,N)
                                        elif SN == 'FATECI':
                                            Result = CalcStat("MainCI",L,N)
                                        elif SN == 'FATET':
                                            Result = RoundDblDown(StatLinInter("PntMPFate","TraitPntSVital","ProgBEnergy","",L,N,2),0)
                                    elif SN < 'FATE':
                                        if SN == 'EVADEPRATPCAP':
                                            Result = CalcStat("BPEPRatPCap",L)
                                        elif SN == 'EVADEPRATPCAPR':
                                            Result = CalcStat("BPEPRatPCapR",L)
                                        elif SN == 'EVADET':
                                            Result = CalcStat("BPET",L,N)
                                    else:
                                        Result = RoundDblDown(StatLinInter("PntMPFate","ItemPntSVital","ProgBEnergy","",L,N,2),0)
                                elif SN > 'FEARRESIST':
                                    if SN > 'FINESSE':
                                        if SN == 'FINESSEC':
                                            Result = StatLinInter("","CreepTraitPntS","CreepTraitProgB","",L,CalcStat("FinesseCI",CalcStat("FinesseCILvlFilter",L,N),N),2)
                                        elif SN == 'FINESSECI':
                                            Result = RoundDblLotro(StatLinInter("PntMPFinesseC","ItemPntS","FinessePRatPB","AdjCreepStd",L,N))
                                        elif SN == 'FINESSECILVLFILTER':
                                            Result = TranslateValue((0.0,),(565,),N)
                                    elif SN < 'FINESSE':
                                        if SN == 'FEARRESISTT':
                                            Result = CalcStat("ResistAddT",L,N)
                                        elif SN == 'FELLWMIT':
                                            Result = EquSng(StatLinInter("PntMPFellWMit","ItemPntS","MitMediumPRatPB","AdjItemMit",L,N,2))
                                        elif SN == 'FELLWMITT':
                                            Result = EquSng(StatLinInter("PntMPFellWMit","TraitPntS","MitMediumPRatPB","AdjTraitMit",L,N,2))
                                    else:
                                        Result = EquSng(StatLinInter("PntMPFinesse","ItemPntS","FinessePRatPB","AdjItemRat",L,N,2))
                                else:
                                    Result = CalcStat("ResistAdd",L,N)
                            elif SN < 'EVADEPRATPC':
                                if SN < 'EVADE':
                                    if SN > 'ELFRDTRAITMORALE':
                                        if SN == 'ELFRDTRAITNCMR':
                                            Result = CalcStat("ElfSorrowFirstbornNCMR",L)
                                        elif SN == 'ELFSORROWFIRSTBORNMORALE':
                                            Result = -CalcStat("MoraleT",L,0.4)
                                        elif SN == 'ELFSORROWFIRSTBORNNCMR':
                                            Result = -CalcStat("NCMRT",L,0.4)
                                    elif SN < 'ELFRDTRAITMORALE':
                                        if SN == 'ELFRDTRAITAGILITY':
                                            Result = CalcStat("ElfAgilityWoodsAgility",L)
                                        elif SN == 'ELFRDTRAITFATE':
                                            Result = CalcStat("ElfFadingFirstbornFate",L)
                                    else:
                                        Result = CalcStat("ElfSorrowFirstbornMorale",L)
                                elif SN > 'EVADE':
                                    if SN > 'EVADEPPRAT':
                                        if SN == 'EVADEPRATP':
                                            Result = CalcStat("BPEPRatP",L,N)
                                        elif SN == 'EVADEPRATPA':
                                            Result = CalcStat("BPEPRatPA",L)
                                        elif SN == 'EVADEPRATPB':
                                            Result = CalcStat("BPEPRatPB",L)
                                    elif SN < 'EVADEPPRAT':
                                        if SN == 'EVADEC':
                                            Result = CalcStat("BPEC",L,N)
                                        elif SN == 'EVADECI':
                                            Result = CalcStat("BPECI",L,N)
                                        elif SN == 'EVADEPBONUS':
                                            Result = CalcStat("BPEPBonus",L)
                                    else:
                                        Result = CalcStat("BPEPPRat",L,N)
                                else:
                                    Result = CalcStat("BPE",L,N)
                            else:
                                Result = CalcStat("BPEPRatPC",L)
                        elif SN > 'FINESSEPPRAT':
                            if SN > 'FREEPAUDACITYMELDMGP':
                                if SN < 'FREEPBATPROMDMGB':
                                    if SN > 'FREEPAUDACITYRNGDMGP':
                                        if SN == 'FREEPAUDACITYRNGREDP':
                                            Result = CalcStat("FreepAudacityRedP",L)
                                        elif SN == 'FREEPAUDACITYTACDMGP':
                                            Result = CalcStat("FreepAudacityDmgP",L)
                                        elif SN == 'FREEPAUDACITYTACREDP':
                                            Result = CalcStat("FreepAudacityRedP",L)
                                    elif SN < 'FREEPAUDACITYRNGDMGP':
                                        if SN == 'FREEPAUDACITYMELREDP':
                                            Result = CalcStat("FreepAudacityRedP",L)
                                        elif SN == 'FREEPAUDACITYMORALEP':
                                            if 1 <= L <= 60:
                                                Result = EquSng(LinInter(((1,16,17,36,41),(0.5,1.3,1.4,1.4,1.4)),L))
                                        elif SN == 'FREEPAUDACITYREDP':
                                            if 1 <= L <= 60:
                                                Result = EquSng(LinInter(((1,16,17,36,41),(1.5,1.5,0.5,0.5,0.5)),L))
                                    else:
                                        Result = CalcStat("FreepAudacityDmgP",L)
                                elif SN > 'FREEPBATPROMDMGB':
                                    if SN > 'FREEPBATPROMRNGDMGP':
                                        if SN == 'FREEPBATPROMTACDMGP':
                                            Result = EquSng(CalcStat("FreepBatPromDmgB",L)*0.005)
                                        elif SN == 'FREEPBATPROMVITALB':
                                            if 1 <= L <= 15:
                                                Result = RoundDbl(LinInter(((1,10,15),(110.0,115.0,120.0)),L),0)
                                        elif SN == 'FROSTMIT':
                                            Result = CalcStat("DmgTypeMit",L,N)
                                    elif SN < 'FREEPBATPROMRNGDMGP':
                                        if SN == 'FREEPBATPROMHEALTHP':
                                            Result = EquSng(CalcStat("FreepBatPromVitalB",L)*0.01)
                                        elif SN == 'FREEPBATPROMMELDMGP':
                                            Result = EquSng(CalcStat("FreepBatPromDmgB",L)*0.005)
                                        elif SN == 'FREEPBATPROMPOWERP':
                                            Result = EquSng(CalcStat("FreepBatPromVitalB",L)*0.01)
                                    else:
                                        Result = EquSng(CalcStat("FreepBatPromDmgB",L)*0.005)
                                else:
                                    if 1 <= L <= 15:
                                        Result = RoundDbl(LinInter(((1,5,6,9,10,15),(10.0,10.0,12.0,12.0,12.6,14.6)),L),0)
                            elif SN < 'FREEPAUDACITYMELDMGP':
                                if SN < 'FINESSET':
                                    if SN > 'FINESSEPRATPB':
                                        if SN == 'FINESSEPRATPC':
                                            Result = 0.5
                                        elif SN == 'FINESSEPRATPCAP':
                                            Result = 50.0
                                        elif SN == 'FINESSEPRATPCAPR':
                                            Result = CalcStat("FinessePRatPB",L)*CalcStat("FinessePRatPC",L)
                                    elif SN < 'FINESSEPRATPB':
                                        if SN == 'FINESSEPRATP':
                                            Result = CalcPercAB(CalcStat("FinessePRatPA",L),CalcStat("FinessePRatPB",L),CalcStat("FinessePRatPCap",L),N)
                                        elif SN == 'FINESSEPRATPA':
                                            Result = 150.0
                                    else:
                                        Result = CalcStat("BRatStandard",L)
                                elif SN > 'FINESSET':
                                    if SN > 'FOODNCPRL':
                                        if SN == 'FOODRESIST':
                                            Result = CalcStat("Resist",L,N*(30.0/36.0))
                                        elif SN == 'FREEPAUDACITYCCDP':
                                            if 1 <= L <= 60:
                                                Result = EquSng(LinInter(((1,16,17,41,60),(0.5,0.5,0.4,0.4,0.4)),L))
                                        elif SN == 'FREEPAUDACITYDMGP':
                                            if 1 <= L <= 60:
                                                Result = EquSng(LinInter(((1,16,17,36,41),(0.75,0.75,1.15,1.25,1.25)),L))
                                    elif SN < 'FOODNCPRL':
                                        if SN == 'FIREMIT':
                                            Result = CalcStat("DmgTypeMit",L,N)
                                        elif SN == 'FIREMITT':
                                            Result = CalcStat("DmgTypeMitT",L,N)
                                        elif SN == 'FOODNCMRL':
                                            Result = CalcStat("NCMR",L,N*0.8)
                                    else:
                                        Result = CalcStat("NCPR",L,N*1.2)
                                else:
                                    Result = EquSng(StatLinInter("PntMPFinesseT","TraitPntS","FinessePRatPB","AdjTraitRat",L,N,2))
                            else:
                                Result = CalcStat("FreepAudacityDmgP",L)
                        else:
                            Result = CalcRatAB(CalcStat("FinessePRatPA",L),CalcStat("FinessePRatPB",L),CalcStat("FinessePRatPCapR",L),N)
                    else:
                        Result = CalcStat("DmgTypeMitT",L,N)
                else:
                    Result = ""
            else:
                Result = ""
        else:
            Result = CalcStat("CritDefT",L,0.8)
    else:
        Result = CalcStat("ResistT",L,1.6)

    return Result

# Support defs for CalcStat. These consist of implementations of more complex calculation types, decode methods for parameter "C" and rounding/min/max/compare defs for floating point numbers.

# ****************** Calculation Type support defs ******************

# DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD
# DataTableValue: Takes a value from an array table.

def DataTableValue(vDataArray, dIndex):
    iIndex = RoundDbl(dIndex)
    return vDataArray[0] if iIndex <= 1 else vDataArray[-1] if iIndex >= len(vDataArray) else vDataArray[iIndex-1]

# EEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE
# ExpFmod: Exponential function based on percentage.
# Common percentage values are around ~5.5% for between levels and ~20% jumps between level segments.

def ExpFmod(dVal, dLstart, dPlvl, dLvl, vAdd = 0, vDec = None):
    dRng = dLvl - dLstart + 1
    if dRng <= 0: return dVal

    dFac = 1 + dPlvl / 100
	
    if vDec is None:
        dFacExp = pow(dFac, dRng)
        return dVal * dFacExp + vAdd * ((dFacExp - 1) / (dFac - 1))

    dResult = dVal
    dL = dLstart
    while dL <= dLvl:
        dResult = RoundDbl(dResult * dFac + vAdd, vDec)
        dL += 1
    return dResult

# IIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII
# LinInter: Linear Interpolation, given simple graph point data {{levels},{values}}

def LinInter(dProgGraph, dLvl):
    # parameter processing
    dLevels = dProgGraph[0]
    dValues = dProgGraph[1]

    # find interval points for requested level
    iHigh = 1
    iMax = len(dLevels) - 1
    while iHigh < iMax and dLvl > dLevels[iHigh]:
        iHigh += 1
    iLow = iHigh - 1

    # return interpolated value from the interval graph points
    return LinFmod(1, dValues[iLow], dValues[iHigh], dLevels[iLow], dLevels[iHigh], dLvl)

# PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
# CalcPercAB: Calculates the percentage out of a rating based on the AB formula.

def CalcPercAB(dA, dB, dPCap, dR):
    if dR <= 0: return 0
    dResult = dA / (1 + dB / dR)
    return dPCap if dResult >= dPCap else dResult

# RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR
# CalcRatAB: Calculates the rating out of a percentage based on the AB formula.

def CalcRatAB(dA, dB, dCapR, dP):
    if dP <= 0: return 0
    dResult = dB / (dA / dP - 1)
    return dCapR if dResult >= dCapR else dResult

# SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS
# StatLinInter: (Normalized) Stat Linear Interpolating

def StatLinInter(sPntMP, sProgScheme, sProgBase, sAdj, dLvl, vNorC, vRoundType = None):
    # parameter processing
    dN = 1; sC = ''
    if isinstance(vNorC, (int, float)):
        dN = vNorC
    elif isinstance(vNorC, str):
        sC = vNorC

    dProgScheme = CalcStat(sProgScheme, dLvl)
    dAccessLvls = dProgScheme[0]
    dBaseLvls = dProgScheme[1]

    # find interval points for requested level
    iHigh = 1
    iMax = len(dAccessLvls) - 1
    while iHigh < iMax and dLvl > dAccessLvls[iHigh]:
        iHigh += 1
    iLow = iHigh - 1

    dAccessLvlLow = dAccessLvls[iLow]
    dAccessLvlHigh = dAccessLvls[iHigh]

    if sProgBase:
        # get values from base progression if given
        dValLow = CalcStat(sProgBase, dBaseLvls[iLow], sC)
        dValHigh = CalcStat(sProgBase, dBaseLvls[iHigh], sC)
    else:
        # if not given: expect the base levels to contain the values directly
        dValLow = dBaseLvls[iLow]
        dValHigh = dBaseLvls[iHigh]

    # graph point multiplications
    if sPntMP:
        dValLow *= CalcStat(sPntMP, dAccessLvlLow, sC)
        dValHigh *= CalcStat(sPntMP, dAccessLvlHigh, sC)
    if sAdj:
        dValLow *= CalcStat(sAdj, dAccessLvlLow, sC)
        dValHigh *= CalcStat(sAdj, dAccessLvlHigh, sC)

    # return interpolated value from the calculated graph points
    return LinFmod(dN, dValLow, dValHigh, dAccessLvlLow, dAccessLvlHigh, dLvl, vRoundType)

# TTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTTT
# LinFmod: Linear Interpolation function using 2 points with some optional modifications.
# Connects point (dLstart,dVal*dFstart) with (dLend,dVal*dFend).
# Usually used with dVal=1 and dFstart/dFend containing unrelated points or dVal=# and dFstart/dFend containing multiplier factors.
# Modification for points: rounding.

def LinFmod(dVal, dFstart, dFend, dLstart, dLend, dLvl, vRoundType = None):
    iRoundType = vRoundType if isinstance(vRoundType, (int, float)) else 0

    dVstart = dVal * dFstart
    dVend = dVal * dFend
    if iRoundType == 1: # Standard/Base Progressions
        dVstart = RoundDblProg(dVstart)
        dVend = RoundDblProg(dVend)
    elif iRoundType == 2: # Normalized Stat (by statpts) Progressions
        dVstart = RoundDblLotro(dVstart)
        dVend = RoundDblLotro(dVend)
    elif iRoundType == 3: # ICMR/NCMR (by statpts) Progressions
        dVstart = RoundDblMorReg(dVstart)
        dVend = RoundDblMorReg(dVend)

    # return point value directly if requested level is a low/high interval point
    if dLvl == dLstart: return dVstart
    if dLvl == dLend: return dVend

    if dLstart == dLend: return 0 # can't interpolate, return 0

    # return interpolated value from the calculated graph points
    return (dVstart * (dLend - dLvl) + (dLvl - dLstart) * dVend) / (dLend - dLstart)

# VVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVVV
# TranslateValue: translates a value to an other by using a lookup table and a result table.
# If the value is not found in the lookup table then the function returns the default value, which is the last element in the result table.
# Object types allowed are both numbers (doubles, integers) and strings (non case sensitive matching) and may be mixed.

def TranslateValue(vSourceData, vResultData, vSearch):
    if isinstance(vSearch, (int, float)):
        for iSrc, vSrc in enumerate(vSourceData):
            if isinstance(vSrc, (int, float)) and vSrc == vSearch:
                return vResultData[iSrc]
    elif isinstance(vSearch, str):
        sSearch = vSearch.strip().upper()
        for iSrc, vSrc in enumerate(vSourceData):
            if isinstance(vSrc, str) and vSrc == sSearch:
                return vResultData[iSrc]

    return vResultData[-1] # return default value

# ****************** Parameter "C" decode support functions ******************

# ArmCodeIndex: returns a specified index from an Armour Code.
# sACode string:
# 1st position: H=heavy, M=medium, L=light
# 2nd position: H=head, S=shoulders, CL=cloak/back, C=chest, G=gloves, L=leggings, B=boots, Sh=shield
# 3rd position: W=white/common, Y=yellow/uncommon, P=purple/rare, T=teal/blue/incomparable, G=gold/legendary/epic
# Note: no such thing exists as a heavy, medium or light cloak, so no H/M/L in cloak codes (cloaks go automatically in the M class since U23, although historically this was L)

def ArmCodeIndex(sACode, iI):
    sArmCode = sACode.strip().upper()
    if not sArmCode: return 0

    # get positional codes and make some corrections
    sArmCat = sArmCode[0]
    sArmType = sArmCode[1] if len(sArmCode) > 1 else ''
    sArmCol = sArmCode[2] if len(sArmCode) > 2 else ''

    if sArmType == 'S' and sArmCol == 'H':
        sArmType = 'SH'
        sArmCol = sArmCode[3] if len(sArmCode) > 3 else ''
    elif sArmCat == 'C' and sArmType == 'L':
        sArmCat = 'M'
        sArmType = 'CL'
    else:
        sArmType = ' ' + sArmType

    if iI == 1:
        return 'HML'.find(sArmCat) + 1
    elif iI == 2:
        return ' H SCL C G L BSH'.find(sArmType) // 2 + 1
    elif iI == 3:
        return 'WYPTG'.find(sArmCol) + 1

    return 0

# EnumIndex: returns an index in a Enum string for a character at a specified index in a Code string
# returns 0 for unknown or missing character

def EnumIndex(sCodeChars, iCodeIndex, sEnumChars):
    sCode = sCodeChars.strip().upper()
    if not sCode: return 0 # no code given

    if 1 > iCodeIndex or iCodeIndex > len(sCode): return 0 # no character available for specified index
    sChar = sCode[iCodeIndex-1]

    return sEnumChars.find(sChar) + 1 # returns index of char in Enum string or 0 if not found

# RomanRankDecode: converts a string with a Roman number in characters, to an integer number.
# used for Legendary Item Title calculation.

sRomanRankChars = ("M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I")
iRomanRankValues = (1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1)

def RomanRankDecode(sRCode):
    sRomanCode = sRCode.strip().upper()
    if not sRomanCode: return 0

    iValue = 0

    C = 0
    iCodeLen = len(sRomanCode)
    while C < iCodeLen:
        iCharFound = None
        for I in range(13):
            iCharLen = 1 + (I % 2)
            if C + iCharLen <= iCodeLen and sRomanCode[C:C + iCharLen] == sRomanRankChars[I]:
                iCharFound = I
                break
        if iCharFound is None: break  # found unknown character: terminate
        iValue += iRomanRankValues[iCharFound]
        C += iCharLen

    return iValue

# ****************** Misc. floating point support functions ******************

# Misc. functions for floating point: rounding etc.
# For roundings: vDec is number of decimals.

# Floating point numbers bring errors into the calculation, both inside the Lotro-client and in this function collection. This is why a 100% match with the stats in Lotro is impossible.
# Anyway, to compensate for some errors, we use a calculation deviation correction value. This makes for instance 24.49999999 round to 25, as it's assumed that 24.5 was intended as outcome of a formula.
DblCalcDev = 1e-8
DblCorrDown = DblCalcDev
DblCorrNormal = 0.5 + DblCalcDev
DblCorrUp = 1 - DblCalcDev

def CorrectDbl(dNum, dCorrection, dDec):
    if dNum == 0: return dNum

    dSignedCorrection = -dCorrection if dNum < 0 else dCorrection

    if dDec == 0: return math.trunc(dNum + dSignedCorrection)

    dFactor = 10**dDec
    return math.trunc(dNum * dFactor + dSignedCorrection) / dFactor

def RoundDbl(dNum, vDec = 0):
    return CorrectDbl(dNum, DblCorrNormal, vDec)

def RoundDblDown(dNum, vDec = 0):
    return CorrectDbl(dNum, DblCorrDown, vDec)

def RoundDblUp(dNum, vDec = 0):
    return CorrectDbl(dNum, DblCorrUp, vDec)

def RoundDblLotro(dNum):
    if 0 > dNum >= -2: return -2
    dAbsNum = math.fabs(dNum)
    if dAbsNum <= 1000: return CorrectDbl(dNum, DblCorrUp, 0)
    return CorrectDbl(dNum, DblCorrUp, 2 - math.floor(math.log10(dAbsNum)))

def RoundDblMorReg(dNum):
    dAbsNum = math.fabs(dNum)
    if dAbsNum <= 100: return CorrectDbl(dNum, DblCorrUp, 2)
    if dAbsNum <= 1000: return CorrectDbl(dNum, DblCorrUp, 1)
    return CorrectDbl(dNum, DblCorrUp, 2 - math.floor(math.log10(dAbsNum)))

def RoundDblProg(dNum):
    if dNum == 0: return dNum
    return CorrectDbl(dNum, DblCorrNormal, 2 - math.floor(math.log10(math.fabs(dNum)) + 0.5))

# converts a double value into the equivalent of a single float value
def EquSng(vVal):
    return struct.unpack('>f', struct.pack('>f', vVal))[0]

# converts a double value into the decimal representation of an equivalent single float value
def DecSng(vVal):
    dVal = EquSng(vVal)
    if dVal == 0:
        # return 0 when 0
        return 0
    # calculate decimals interval for a max total of 8 digit precision
    # 0.09#######: 9 to 2
    # 0.9#######: 8 to 1
    # 9.#######: 7 to 0
    # 9#.######: 6 to -1
    # 9##.#####: 5 to -2 etc
    iDecMin = 8 - (math.floor(math.log10(math.fabs(dVal))) + 1)
    iDecMax = iDecMin - 7
    # result always needs to be rounded at least once, even if the result is not the same as the original equiv. float value
    dResult = CorrectDbl(dVal, DblCorrNormal, iDecMin)
    # search for the least number of decimals, while still keeping the same single value
    iDec = iDecMin - 1
    while iDec >= iDecMax:
        dTest = CorrectDbl(dVal, DblCorrNormal, iDec) # test value with ever less precision
        if dTest != dResult:
            if EquSng(dTest) == dVal:
                dResult = dTest
            else:
                # (test)value contains no longer the same single value
                break
        iDec = iDec - 1
    return dResult
