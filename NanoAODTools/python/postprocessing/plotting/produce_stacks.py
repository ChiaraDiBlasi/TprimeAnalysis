#!/usr/bin/env python3
import ROOT
import os
import sys
sys.path.append('../')
from make_stack import make_stack_with_ratio
from samples.samples import *
import importlib.util
# from variables import *
import copy
import json
import numpy as np
import cmsstyle as CMS
import array
ROOT.gROOT.SetBatch()
ROOT.gStyle.SetOptStat(0)
ROOT.TH1.AddDirectory(False)
import yaml
import optparse
import math
from types import SimpleNamespace
config = {}
config_paths = os.environ.get('PWD')+'/../config/config.yaml'
if os.path.exists(config_paths):
    with open(config_paths, "r") as _f:
        config = yaml.safe_load(_f) or {}
    print(f"Loaded config file from {config_paths}")
else:
    print(f"Config file not found in {config_paths}, exiting")
    sys.exit(1)


usage                   = 'python3 produce_stacks.py --era <era> --subera <subera>'
parser                  = optparse.OptionParser(usage)
parser.add_option("--era",          dest="era",         type="string",                                                  help="era tag: 2022, 2022EE, 2023, 2023postBPix, Full2022, Full2023, Full2022_Full2023")
parser.add_option("--subera",       dest="subera",      type="string",  default="",                                     help="Sub-era tag: C, D, E, ...")
parser.add_option('--varfile',      dest='varfile',     type=str,       default="../variables.py",                      help='Path to the variable file')
(opt, args)             = parser.parse_args()
################## input parameters
extraText                           = "Work in Progress"
extraSpace                          = 0.1
iPos                                = 0                 # Position of the legend (0: top-right, 1: top-left, etc.)
blind                               = False             # Set to True if you want to blind the data
allow_missing_nominal               = True              # Use the name without the final _nominal if the MC nominal histogram is missing
skip_missing_regions                = True              # Skip a variable/region if a signal or background nominal histogram is missing
scale_signals                       = config["plotting"]["scale_signals"]                # Scaling factor for the signals
era                                 = opt.era
subera                              = opt.subera

#### LOAD variables.py ####
varfile         = opt.varfile
variables_path  = os.path.abspath(varfile)
spec            = importlib.util.spec_from_file_location("variables", variables_path)
variables       = importlib.util.module_from_spec(spec)
spec.loader.exec_module(variables)
cut             = variables.requirements  # ---> see variables.py
regions         = variables.regions       # ---> see variables.py
vars            = variables.vars          # ---> variables.py
var2d           = variables.vars2D        # ---> variables.py
plot_logy       = getattr(variables, "plot_logy", True)  # optional in variables.py, False for linear y-axis




lumi_dict                           = config["plotting"]["lumi_dict"]
#lumi_dict["Full2022"]               = lumi_dict["2022"] + lumi_dict["2022EE"]
#lumi_dict["Full2023"]               = lumi_dict["2023"] + lumi_dict["2023postBPix"]
#lumi_dict["Full2022_Full2023"]      = lumi_dict["Full2022"] + lumi_dict["Full2023"]
#lumi_dict["Full2022"]               = lumi_dict["2022"] + lumi_dict["2022EE"]
#lumi_dict["Full2023"]               = lumi_dict["2023"] + lumi_dict["2023postBPix"]
#lumi_dict["Full2022_Full2023"]      = lumi_dict["Full2022"] + lumi_dict["Full2023"]


folder_dict                         = config["plotting"]["folder_dict"]
folder_www_dict                     = config["plotting"]["folder_www_dict"] 


datasets_dict                       = config["plotting"]["datasets_to_plot"]
#datasets_dict["Full2022"]           = datasets_dict["2022"] + datasets_dict["2022EE"]
#datasets_dict["Full2023"]           = datasets_dict["2023"] + datasets_dict["2023postBPix"]
#datasets_dict["Full2022_Full2023"]  = datasets_dict["Full2022"] + datasets_dict["Full2023"]
#datasets_dict["Full2022"]           = datasets_dict["2022"] + datasets_dict["2022EE"]
#datasets_dict["Full2023"]           = datasets_dict["2023"] + datasets_dict["2023postBPix"]
#datasets_dict["Full2022_Full2023"]  = datasets_dict["Full2022"] + datasets_dict["Full2023"]

json_file_dict                      = config["dict_samples"]
#json_file_dict["2022EE"]            = json_file_dict["2022"]
#json_file_dict["2023postBPix"]      = json_file_dict["2023"]

#colors_bkg                          = ["#e42536", "#ffcc00", "#bebdb8", "#86c8dd", "#caeba5"]
colors_bkg                          = ["#ffcc00", "#bebdb8", "#e42536", "#86c8dd", "#caeba5"]

#MODIFICA EFFETTUATA QUI
#masses = [10, 50, 100, 150, 200, 250, 300, 350, 400, 500, 600, 700, 800, 1000]
masses = [10, 200, 300, 500, 1000]

skip_missing_regions = True #AGGIUNTO
combined_signal = "TBDM_TTDM_TW_s"
signal_types = ["TBDM_s", "TBDM_ps", "TTDM_ps",  "TTDM_s", "TTto2LDM_s", "TTto2LDM_ps", "TWto2LDM_s", "TWto2LDM_ps", "TWDM_s", "TWDM_ps", combined_signal] 
'''
signal_colour = [
    "#BFFF00",  # 10 GeV
    "#FF00FF",  # 200 GeV
    "#1878B4",  # 300 GeV
    "#FF7F00",  # 1000 GeV
]
'''

signal_colour = [
    "#004D40",  # 10 GeV
    "#FF00FF",  # 200 GeV
    "#0080FF",  # 300 GeV
    "#BFFF00",  # 500 GeV
    "#FF6600",  # 1000 GeV
]

'''
signal_colour = [
    "#542788",  # 10 GeV
    "#7B3294",  # 50 GeV
    "#A34AA2",  # 100 GeV
    "#C65A8E",  # 150 GeV
    "#3546A6",  # 200 GeV
    "#235AB8",  # 250 GeV
    "#1878B4",  # 300 GeV
    "#087E8B",  # 350 GeV
    "#006D77",  # 400 GeV
    "#19764B",  # 500 GeV
    "#477A26",  # 600 GeV
    "#786A19",  # 700 GeV
    "#99551E",  # 800 GeV
    "#643C35",  # 1000 GeV
]
'''

style_signals_dict = {}
for sig in signal_types:
    for mphi, colour in zip(masses, signal_colour):
        style_signals_dict[
            f"{sig} (m_{{#phi}}= {mphi} GeV, m_{{#chi}}=1 GeV)"
        ] = {
            "style": "hist",
            "msize": 0,
            "lcolor": ROOT.TColor.GetColor(colour),
            "lwidth": 2,
            "fstyle": 0,
            "lstyle": ROOT.kSolid
        }
                                   


labels_dict                         = {
                                        "TT":               "t#bar{t}",
                                        "TW":               "tW",
                                        "QCD":              "QCD",
                                        "ZJetsToNuNu":      "Z (#nu#nu) + Jets",
                                        "WJets":            "W (#it{l}#nu) + Jets",
                                    }


labels_dict_signal = {}

for sig in signal_types:
    for mphi in masses:
        labels_dict_signal[f"{sig}_mPhi{mphi}"] = (
            f"{sig} (m_{{#phi}}= {mphi} GeV, m_{{#chi}}=1 GeV)"
        )


labels_dict.update(labels_dict_signal)



systematics_dict                        = config["plotting"]["systematics"]
#systematics_dict["Full2022"]            = list(set(systematics_dict["2022"]) & set(systematics_dict["2022EE"]))
#systematics_dict["Full2023"]            = list(set(systematics_dict["2023"]) & set(systematics_dict["2023postBPix"]))
#systematics_dict["Full2022_Full2023"]   = list(set(systematics_dict["Full2022"]) & set(systematics_dict["Full2023"]))
systematics                             = [f"{syst}_{variation}" for syst in systematics_dict[era] for variation in ["up", "down"]]
if len(systematics) == 0:
    systErr     = False
    print(f"No systematics to be added for year {era}")
else:
    systErr     = True
    print(f"Systematics to be added for year {era}: {systematics}")

if scale_signals != 1:
    style_signals_dict = {key+f" [x{scale_signals}]": style_signals_dict[key] for key in style_signals_dict}
    for key in labels_dict:
        if key in labels_dict_signal or ("Tprime" in key) or ("tDM" in key):
            labels_dict[key] = labels_dict[key] + f" [x{scale_signals}]"





############### SETTINGS ############### 
tot_lumi        = lumi_dict[era + (f"_{subera}" if subera!="" else "")]
json_file       = json_file_dict[era]
datasets        = datasets_dict[era]
print("Datasets to be processed: {}".format(datasets))
if subera != "": # if subera is specified, filter the DATA datasets to include only those corresponding to the specified sub-era, e.g.: DataJetMET_2024 -> DataJetMETC_0_2024, DataJetMETC_1_2024
    for dataset_label in datasets:
        if "Data" in dataset_label:
            datasets.remove(dataset_label)
            d                   = sample_dict[dataset_label]
            if hasattr(d, "components"):
                s_list      = d.components
            else:
                s_list      = [d]
            for c in s_list:
                if subera in c.runP:
                    datasets.append(c.label)
                else:
                    continue
        else:
            continue
run2            = False
run3            = not run2
folder          = folder_dict[era]
folder_www      = folder_www_dict[era]
repostack_www   = folder_www + ("stacks/" if subera=="" else f"stacks_era{subera}/") 

if not os.path.exists(folder):
    os.makedirs(folder, exist_ok=True)
if not os.path.exists(folder_www):
    os.makedirs(folder_www, exist_ok=True)
if not os.path.exists(repostack_www):
    os.makedirs(repostack_www, exist_ok=True)
    print("Created folder 'stacks' at ", folder_www)
"""
if not os.path.exists(folder_www+"index.php"):
    shutil.copy("/eos/user/l/lfavilla/www/index.php", folder_www)
if not os.path.exists(repostack_www+"index.php"):
    shutil.copy("/eos/user/l/lfavilla/www/index.php", repostack_www)

"""




# Load the JSON file
if isinstance(json_file, list):                 # multiple json files, when combining years
    samples = {}
    for jf in json_file:
        with open(jf, "r") as file:
            samples.update(json.load(file))
elif isinstance(json_file, str):                # single json file, when running on a single era/year
    with open(json_file, "r") as file:
        samples = json.load(file)

print("Parameters setted")
print("era+subera       = {}".format(era + (f"_{subera}" if subera!="" else "")))
print("cut              = {}".format(cut))
print("lumi (fb)        = {}".format(str(tot_lumi)))
print("input datasets   = {}".format(datasets))
print("blind            = {}".format(blind))

################# variables & regions definition --> defined in variables.py 
# print("Producing histos:  {}".format([v._name for v in vars[1:]]))
# print("Regions:           {}".format(regions.keys()))

################### utils ###################
def cut_string(cut):
    return cut.replace(" ", "").replace("&&","_").replace(">","_g_").replace(".","_").replace("==","_e_").replace("<", "_l_")

###############################################
################## MAIN CODE ##################
###############################################
inFilePath          = {"Data": [], "signal": [], "bkg": []}
inFile              = {"Data": [], "signal": [], "bkg": []}
inSample            = {"Data": [], "signal": [], "bkg": []}


cut_tag             = cut_string(cut)

for dat in datasets:
    era             = dat.split("_")[-1]
    folder_tmp      = folder_dict[era]
    repohisto_tmp   = folder_tmp + "plots/"
    # repohisto_tmp   = folder_tmp + "plots_rescaled_to_lumi/"
    d               = sample_dict[dat]
    if hasattr(d, "components"):
        s_list      = d.components
    else:
        s_list      = [d]
    for s in s_list:
        if "Data" in s.label:
            inFilePath["Data"].append(repohisto_tmp + s.label + ".root")
            inFile["Data"].append(ROOT.TFile.Open(repohisto_tmp + s.label + ".root"))
            inSample["Data"].append(s)
        #MODIFICA EFFETTUATA QUI
        elif any(sig in s.label for sig in signal_types):
            signal_key = s.label.rsplit("_", 2)[0]
            if signal_key not in labels_dict_signal:
                continue
            print("signals:", s.label)
            inFilePath["signal"].append(repohisto_tmp + s.label + ".root")
            inFile["signal"].append(ROOT.TFile.Open(repohisto_tmp + s.label + ".root"))
            inSample["signal"].append(s)
        else:
            inFilePath["bkg"].append(repohisto_tmp + s.label + ".root")
            inFile["bkg"].append(ROOT.TFile.Open(repohisto_tmp + s.label + ".root"))
            inSample["bkg"].append(s)

if opt.era == "2024":
    for mphi in masses:
        label = f"{combined_signal}_mPhi{mphi}_mChi1_2024"
        path = os.path.join(folder, "plots", f"{label}.root")
        root_file = ROOT.TFile.Open(path)
        if not root_file or root_file.IsZombie():
            raise OSError(f"Impossibile aprire {path}")

        inFilePath["signal"].append(path)
        inFile["signal"].append(root_file)
        inSample["signal"].append(SimpleNamespace(label=label))
### rebinning for MT ###
MT_T_xbins          = array.array('d', [500, 600, 700, 800, 1000, 1400, 2000])
PuppiMET_pt_xbins   = array.array('d', [200, 250, 300, 350, 400, 450, 500, 600, 850])

def MET_xbins(histo):
    # edges of PuppiMET_pt_xbins inside the x axis of histo: the MET histograms start at 200 GeV since the MET>200 regions
    # (variables.py, Nov 2026), at 250 GeV in the older productions, where the 200 edge would make the Rebin fail
    xmin = histo.GetXaxis().GetXmin()
    return array.array('d', [x for x in PuppiMET_pt_xbins if x >= xmin])


#for v in vars:
for v in [var for var in vars if var._name in ["PuppiMET_T1_pt_nominal"]]:
# for v in [var for var in vars if var._name == "MT_T"]:
# for v in [var for var in vars if var._name == "PuppiMET_T1_pt_nominal"]:
# for v in [var for var in vars if var._name in ["LeadingFatJetPt_msoftdrop", "FatJet_msoftdrop_nominal"]]:
# for v in [var for var in vars if var._name in ["MT_T", "PuppiMET_T1_pt_nominal"]]:
    #for r in regions.keys():
    for r in [   
    "AH0lZR_NO_lepVeto",
    "SL_NO_lepVeto",
    "AH1lWR_NO_lepVeto",
    "AH1lWR_NO_lepVeto"


    # Extra-tight
    "SRTop0fjetsResXT_tight_lepVeto",
    "SRTop0fjetsMixXT_tight_lepVeto",
    "SRTop0fjetsMerXT_tight_lepVeto",
    "SRTopatleast1fjetsResXT_tight_lepVeto",
    "SRTopatleast1fjetsMixXT_tight_lepVeto",
    "SRTopatleast1fjetsMerXT_tight_lepVeto",

    # Tight, escludendo extra-tight
    #"SRTopRes0fjets_tight_lepVeto",
    #"SRTopMix0fjets_tight_lepVeto",
    #"SRTopMer0fjets_tight_lepVeto",
    #"SRTopResatleast1fjets_tight_lepVeto",
    #"SRTopMixatleast1fjets_tight_lepVeto",
    #"SRTopMeratleast1fjets_tight_lepVeto",

    # Loose, escludendo tight
    #"SRTop0fjetsResLoose_tight_lepVeto",
    #"SRTop0fjetsMixLoose_tight_lepVeto",
    #"SRTop0fjetsMerLoose_tight_lepVeto",
    #"SRTopatleast1fjetsResLoose_tight_lepVeto",
    #"SRTopatleast1fjetsMixLoose_tight_lepVeto",
    #"SRTopatleast1fjetsMerLoose_tight_lepVeto",
    "SR2Top0fjetsResXT_tight_lepVeto",
    "SR2Top0fjetsMixXT_tight_lepVeto",
    "SR2Top0fjetsMerXT_tight_lepVeto",
    "SR2Topatleast1fjetsResXT_tight_lepVeto",
    "SR2Topatleast1fjetsMixXT_tight_lepVeto",
    "SR2Topatleast1fjetsMerXT_tight_lepVeto",
    "SR2Top0fjetsRes_tight_lepVeto",
    "SR2Top0fjetsMix_tight_lepVeto",
    "SR2Top0fjetsMer_tight_lepVeto",
    "SR2Topatleast1fjetsRes_tight_lepVeto",
    "SR2Topatleast1fjetsMix_tight_lepVeto",
    "SR2Topatleast1fjetsMer_tight_lepVeto"
    ]:
        if skip_missing_regions:
            histo_name = f"{v._name}_{r}_nominal"
            mc_files = zip(inFile["signal"] + inFile["bkg"], inFilePath["signal"] + inFilePath["bkg"])
            missing_input = next((path for f, path in mc_files if not f or f.IsZombie() or not f.Get(histo_name)), None)
            if missing_input is not None:
                print(f"Salto {v._name}, regione {r}: {histo_name} non disponibile in {missing_input}")
                continue
        
    # for r in ["SRTop"]:
    # for r in ["AH"]:
    # for r in ["SL"]:
    # for r in ["SRTopLoose"]:
    # for r in ["AH1lWR"]:
        ###############################################
        ############ PreProcess Histograms ############
        ############ normalization to Lumi ############
        ###############################################
        ROOT.TH1.SetDefaultSumw2()
        histo_bkg_dict                  = {}
        #ho provato a cambiare qui l'ordine degli stack
        histo_bkg_dict["nominal"]       = {
                                            "tW":                       None,
                                            "QCD":                      None,
                                            "t#bar{t}":                 None,
                                            "t#bar{t}":                 None,
                                            "Z (#nu#nu) + Jets":        None,
                                            "W (#it{l}#nu) + Jets":     None
                                            }
        histo_bkg_dict["err_syst"]      = None
        histo_data                      = None
        #MODIFICA EFFETTUATA QUI
        #histo_signals_dict              = {}
        histo_signals_dict = {sig: {} for sig in signal_types}
        #MODIFICA EFFETTUATA QUI
        #histo_signals_dict              = {}

        histo_signals_dict = {sig: {} for sig in signal_types}

        # print(f"Processing variable {v._name} in region {r}")

        ##### Normalize Signals (Lumi) ######
        # print("Processing Signals")
        for i, (f,s) in enumerate(zip(inFile["signal"], inSample["signal"])):
            histo_name                          = v._name+"_"+r+"_"+"nominal"
            #histo_name                          = v._name+"_"+r
            tmp                                 = None
            print(f"File: {f.GetName()} | Istogramma: {histo_name}", flush=True)
            tmp                                 = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
            era                                 = s.label.split("_")[-1]

            lumi                                = tot_lumi if subera else lumi_dict[era]
            if v._name == "MT_T":
                tmp_                            = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                tmp                             = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            elif v._name == "PuppiMET_T1_pt_nominal":
                tmp_                            = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                tmp                             = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            signal_key = s.label.rsplit("_", 2)[0]
            sig_sample = signal_key.rsplit("_mPhi", 1)[0]

            if sig_sample != combined_signal and not samples[s.label][s.label]["ntot"]:
                continue

            tmp.Scale(lumi)
            leg_label = labels_dict[signal_key]                
            if scale_signals != 1:
                tmp.Scale(scale_signals)                                        # scale signals for better visibility in the stack plots
            
            if leg_label not in histo_signals_dict[sig_sample]:
                histo_signals_dict[sig_sample][leg_label]   = copy.deepcopy(tmp)
            #MODIFICA EFFETTUATA QUI: questo else non dovrebbe servirci, perché somma il contenuto di isotgrammi con lo stesso nome
            #else:
                #histo_signals_dict[leg_label].Add(copy.deepcopy(tmp))
        # print("Finished Processing Signals\n")

        ##### Normalize Backgrounds (Lumi) ######
        # print("Processing Backgrounds")
        # NOMINAL #
        err_dict_SystSampleBin              = {syst: {} for syst in systematics}
        for i, (f,s) in enumerate(zip(inFile["bkg"], inSample["bkg"])):
            histo_name                      = v._name+"_"+r+"_"+"nominal"
            #histo_name                      = v._name+"_"+r
            tmp                             = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
            era                             = s.label.split("_")[-1]
            lumi                            = tot_lumi if subera else lumi_dict[era]
            if v._name == "MT_T":
                tmp_                        = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                tmp                         = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            elif v._name == "PuppiMET_T1_pt_nominal":
                tmp_                        = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                tmp                         = copy.deepcopy(tmp_)
                tmp.SetName(histo_name)
            if len(samples[s.label][s.label]["ntot"]):
                tmp.Scale(lumi)
            else:
                continue
            tmp_nom                         = copy.deepcopy(tmp)
            nbins                           = tmp_nom.GetNbinsX()
            leg_label                       = labels_dict[s.process.split("_")[0]]
            if histo_bkg_dict["nominal"][leg_label] is None:
                histo_bkg_dict["nominal"][leg_label]   = copy.deepcopy(tmp_nom)
            else:
                histo_bkg_dict["nominal"][leg_label].Add(copy.deepcopy(tmp_nom))
            
            
            
            # SYSTEMATICS #
            for syst in systematics:
                err_dict_SystSampleBin[syst][s.label]     = []
                histo_name                  = v._name+"_"+r+"_"+syst
                tmp                         = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
                if v._name == "MT_T":
                    tmp_                    = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                    tmp                     = copy.deepcopy(tmp_)
                    tmp.SetName(histo_name)
                elif v._name == "PuppiMET_T1_pt_nominal":
                    tmp_                    = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                    tmp                     = copy.deepcopy(tmp_)
                    tmp.SetName(histo_name)
                if len(samples[s.label][s.label]["ntot"]):
                    tmp.Scale(lumi)
                else:
                    continue
                tmp_syst                    = copy.deepcopy(tmp)

                for bin in range(1, nbins+1):
                    value_nom               = tmp_nom.GetBinContent(bin)
                    value_syst              = tmp_syst.GetBinContent(bin)
                    err_dict_SystSampleBin[syst][s.label].append(value_nom - value_syst)
        
        # Combine systematic errors from different backgrounds in quadrature #
        errSyst_up                      = []
        errSyst_down                    = []
        err_dict_SystBin                = {}
        for syst in systematics:
            err_dict_SystBin[syst]      = []
            for bin in range(nbins):
                err_dict_SystBin[syst].append(math.hypot(*[err_dict_SystSampleBin[syst][s.label][bin] for s in inSample["bkg"]]))
        
        for bin in range(nbins):
            # print(f"eyU in bin {bin} --> {[err_dict_SystSampleBin[syst][s.label][bin] for s in inSample['bkg'] for syst in systematics if 'up' in syst]}")
            # print(f"eyD in bin {bin} --> {[err_dict_SystSampleBin[syst][s.label][bin] for s in inSample['bkg'] for syst in systematics if 'down' in syst]}")
            errSyst_up.append(math.hypot(*[err_dict_SystBin[syst][bin] for syst in systematics if "up" in syst]))
            errSyst_down.append(math.hypot(*[err_dict_SystBin[syst][bin] for syst in systematics if "down" in syst]))

        # print(f"err_dict_SystSampleBin: {err_dict_SystSampleBin}")
        # print(f"err_dict_SystBin:       {err_dict_SystBin}")
        # print(f"errSyst_up:             {errSyst_up}")
        # print(f"errSyst_down:           {errSyst_down}")

        
        # histo_bkg_dict["err_syst"] = ROOT.TGraphAsymmErrors(nbins,
        #                                                     array.array("d", [tmp_nom.GetBinCenter(bin) for bin in range(1, nbins+1)]),
        #                                                     array.array("d", [0.0 for bin in range(nbins)]),
        #                                                     array.array("d", [tmp_nom.GetBinWidth(bin)/2.0 for bin in range(1, nbins+1)]),
        #                                                     array.array("d", [tmp_nom.GetBinWidth(bin)/2.0 for bin in range(1, nbins+1)]),
        #                                                     array.array("d", errSyst_up),
        #                                                     array.array("d", errSyst_down)
        #                                                     ) # n, x, y, exl, exh, eyl, eyh
        # print(array.array("d", [tmp_nom.GetBinLowEdge(bin) for bin in range(1, nbins+2)]))
        histo_bkg_dict["err_syst_up"]   = ROOT.TH1D(v._name+"_"+r+"_"+"err_syst_up", "", nbins, array.array("d", [tmp_nom.GetBinLowEdge(bin) for bin in range(1, nbins+2)]))
        histo_bkg_dict["err_syst_down"] = ROOT.TH1D(v._name+"_"+r+"_"+"err_syst_down", "", nbins, array.array("d", [tmp_nom.GetBinLowEdge(bin) for bin in range(1, nbins+2)]))
        for bin in range(1, nbins+1):
            histo_bkg_dict["err_syst_up"].SetBinContent(bin, errSyst_up[bin-1])
            # histo_bkg_dict["err_syst_up"].SetBinError(bin, 0.0)
            histo_bkg_dict["err_syst_down"].SetBinContent(bin, -errSyst_down[bin-1])
            # histo_bkg_dict["err_syst_down"].SetBinError(bin, 0.0)
        # print("Finished Processing Backgrounds\n")

        ##### Data #####
        # print("Processing Data")
        #if (not blind) and ((not ("SR" in r) or ("Loose" in r)) or (("SR" in r) and not ("SRTop" in r))):
        #if not blind:
        if (not blind) and (not r.startswith("SRTop")):
            if not v._MConly:
                histo_name                          = v._name+"_"+r
                for f, s in zip(inFile["Data"], inSample["Data"]):
                    tmp                             = copy.deepcopy(ROOT.TH1D(f.Get(histo_name)))
                    if v._name == "MT_T":
                        tmp_                        = tmp.Rebin(len(MT_T_xbins)-1, histo_name+"_", MT_T_xbins)
                        tmp                         = copy.deepcopy(tmp_)
                        tmp.SetName(histo_name)
                    elif v._name == "PuppiMET_T1_pt_nominal":
                        tmp_                        = tmp.Rebin(len(MET_xbins(tmp))-1, histo_name+"_", MET_xbins(tmp))
                        tmp                         = copy.deepcopy(tmp_)
                        tmp.SetName(histo_name)
                    if histo_data is None:
                        histo_data                  = copy.deepcopy(tmp)
                    else:
                        histo_data.Add(copy.deepcopy(tmp))
        # print("Finished Processing Data\n")


        ###############################
        ########## DRAW STEP ##########
        ###############################

        ##### Drawing Options ######
        if not plot_logy:
            logy    = False
        elif v._name in ["LeadingFatJetPt_msoftdrop", "FatJet_msoftdrop_nominal"]:
            # logy    = False
            logy    = False
        elif "SR" in r:
            # logy = False
            logy    = True
        else:
            logy    = True

        ##### X-axis ######
        xTitle              = v._title
        xMin                = v._xmin
        xMax                = v._xmax
        if "msoftdrop" in v._name:
            xMin            = 72
            xMax            = 108

        ##### Y-axis ######
        yMin_dict ={}

        for sig in signal_types:
            yMin_dict[sig] = min(
                (h.GetMinimum() for h in histo_signals_dict[sig].values()),
                default=0.1 if logy else 0,
                )
        yTitle              = "Events"
        # if (not blind) and not ("SR" in r) and (not v._MConly):
        #if (not blind) and ((not ("SR" in r) or ("SRTopLoose" in r)) or (("SR" in r) and not ("SRTop" in r))) and (not v._MConly):

        if (not blind) and (not v._MConly):
            if histo_data is not None:
                yMax = max(
                    sum(h.GetMaximum() for h in histo_bkg_dict["nominal"].values()),
                    histo_data.GetMaximum()
                )
            else:
                yMax = sum(
                    h.GetMaximum() for h in histo_bkg_dict["nominal"].values()
                )
        else:
            yMax = sum(
                h.GetMaximum() for h in histo_bkg_dict["nominal"].values()
            )
        
        '''
        if (not blind) and (not v._MConly):
            if histo_data is not None:
                yMax = max(
                    sum(h.GetMaximum() for h in histo_bkg_dict["nominal"].values()),
                    histo_data.GetMaximum()
                )
            else:
                yMax            = sum([histo_bkg_dict["nominal"][process].GetMaximum() for process in histo_bkg_dict["nominal"]])
            if len(histo_signals_dict) != 0:
                yMin        = min([h.GetMinimum() for label,h in histo_signals_dict.items()])
            else:
                if logy:
                    yMin    = 1e-1
                else:
                    yMin    = 0
        
        else:
            yMax            = sum([histo_bkg_dict["nominal"][process].GetMaximum() for process in histo_bkg_dict["nominal"]])
            if len(histo_signals_dict) != 0:
                yMin        = min([h.GetMinimum() for label,h in histo_signals_dict.items()])
            else:
                if logy:
                    yMin    = 1e-1
                else:
                    yMin    = 0
        '''

        if logy:
            #yMax            = yMax*100
            yMax            = yMax*1000
            #yMin            = yMin
            #yMin            = yMin
        else:
            #yMax            = yMax*1.6
            yMax            = yMax*2.2
            #yMin            = yMin*0.5
            #yMin            = yMin*0.5
        
        if v._name in ["LeadingFatJetPt_msoftdrop", "FatJet_msoftdrop_nominal"]:
            if r in ("AH", "AH_loose_lepVeto"):
                yMax        = 1300
                yMin        = 0
            elif r=="AH1lWR":
                yMax        = 4000
                yMin        = 0
            elif r=="SL":
                yMax        = 1e4
                yMin        = 0
            elif r in ["SR", "AH0lZR"]:
                yMax        = 200
                yMin        = 0

        ##### Ratio Plot ######
        rTitle          = "Data / MC"
        rMin            = 0.0
        rMax            = 2.0


        ##### Drawing Stacks ######

        for sig in signal_types:
            if not histo_signals_dict[sig]:
                continue


            repostack_www = f"{folder_www}stacks_XT/{sig}/{r}/"
            os.makedirs(repostack_www, exist_ok=True)
            
            canv_name       = "canvas_"+sig+"_"+v._name+"_"+r+"_"+"nominal"
            dicanv          = make_stack_with_ratio(
                                                    canv_name           = canv_name,
                                                    histo_bkg_dict      = histo_bkg_dict,
                                                    histo_data          = histo_data,
                                                    histo_signals_dict  = histo_signals_dict[sig],
                                                    region              = r,
                                                    xMin                = xMin,
                                                    xMax                = xMax,
                                                    yMin                = yMin_dict[sig],
                                                    yMax                = yMax,
                                                    rMin                = rMin,
                                                    rMax                = rMax,
                                                    xTitle              = xTitle,
                                                    yTitle              = yTitle,
                                                    rTitle              = rTitle,
                                                    extraText           = extraText,
                                                    lumi                = tot_lumi,
                                                    extraSpace          = extraSpace,
                                                    iPos                = iPos,
                                                    logy                = logy,
                                                    repo                = repostack_www,
                                                    colors_bkg          = colors_bkg,
                                                    style_signals_dict  = style_signals_dict,
                                                    signals_factor      = scale_signals,
                                                    systErr             = systErr
                                                    )
