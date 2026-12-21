import math
import numpy as np
class variable(object): #La classe variable descrive cosa vuoi istogrammare, RDataFrame deve avere davvero una colonna con quel nome
    def __init__(self, name, title, taglio=None, nbins=None, xmin=None, xmax=None, xarray=None, MConly = False, noUnOvFlowbin = False):
        self._name = name
        self._title = title
        self._taglio = taglio
        self._nbins = nbins
        self._xmin = xmin
        self._xmax = xmax
        self._xarray = xarray
        self._MConly = MConly
        self._noUnOvFlowbin = noUnOvFlowbin
    def __str__(self):
        return  '\"'+str(self._name)+'\",\"'+str(self._title)+'\",\"'+str(self._taglio)+'\",'+str(self._nbins)+','+str(self._xmin)+','+str(self._xmax)
#variable("Top_pt", "Top p_T [GeV]", nbins = 50, xmin = 0 , xmax = 1000)
class variable2D(object):
    def __init__(self, name, xname, yname, xtitle, ytitle, taglio=None, nxbins=None, xmin=None, xmax=None, xarray=None, 
                    nybins=None, ymin=None, ymax=None, yarray=None):
        self._name = name
        self._xname = xname
        self._yname = yname
        self._xtitle = xtitle
        self._ytitle = ytitle
        self._taglio = taglio
        self._nxbins = nxbins
        self._xmin = xmin
        self._xmax = xmax
        self._xarray = xarray
        self._nybins = nybins
        self._ymin = ymin
        self._ymax = ymax
        self._yarray = yarray
    def __str__(self):
        return  '\"'+str(self._name)+'\",\"'+str(self._xtitle)+'\",\"'+str(self._ytitle)+'\",\"'+str(self._taglio)+'\",'+str(self._nxbins)+','+str(self._xmin)+','+str(self._xmax)+','+str(self._nybins)+','+str(self._ymin)+','+str(self._ymax)


### Definition of requeriments for plots (cut), variables and regions

requirements = ""#"leptonveto" #"leptonveto && MET_pt>150 && MinDelta_phi>0.6"

#Sia requirements sia le condizioni associate alle signal/control regions sono stringhe Python, che poi ROOT interpreta come espressioni C++ quando vengono passate a RDataFrame.Filter()
#A quel punto RDataFrame interpreta la stringa come una condizione di selezione evento per evento.
#stringa Python → regions["SR"] → df.Filter(stringa) → ROOT interpreta la stringa → selezione degli eventi → istogramma della regione
#le variabili che compaiono come stringhe sono definite sotto 

######## 1D variables for histos

vars = []

# vars.append(variable(name = "SFbtag_nominal", title= "#omega_{b-tag SF}", nbins = 100, xmin = 0, xmax=2, MConly = True))

#vars.append(variable(name = "MET_pt", title= "p_{T}^{miss} [GeV]", nbins = 6, xmin = 200, xmax=800))
#vars.append(variable(name = "MET_phi", title= "MET #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
vars.append(variable(name = "PuppiMET_pt", title= "p_{T}^{miss}(Puppi) [GeV]", nbins = 12, xmin = 200, xmax=800))
#vars.append(variable(name = "PuppiMET_phi", title= "MET #phi (Puppi) [GeV]", nbins = 6, xmin = -math.pi, xmax=math.pi))
vars.append(variable(name = "PuppiMET_T1_pt_nominal", title= "p_{T}^{miss}(Puppi) nominal [GeV]", nbins = 12, xmin = 250, xmax=850))
vars.append(variable(name = "PuppiMET_T1_phi_nominal", title= "Puppi MET #phi nominal", nbins = 6, xmin = -math.pi, xmax=math.pi))

#vars.append(variable(name = "LeadingJetPt_pt", title= "Leading Jet p_{T} [GeV]", nbins = 8, xmin = 50, xmax=850))
# vars.append(variable(name = "LeadingJetPt_eta", title= "Leading Jet #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingJetPt_phi", title= "Leading Jet #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
# vars.append(variable(name = "LeadingJetPt_mass", title= "Leading Jet mass [GeV]", nbins = 10, xmin = 50, xmax=550))

#vars.append(variable(name = "LeadingFatJetPt_pt", title= "Leading FatJet p_{T} [GeV]", nbins = 8, xmin = 50, xmax=850))
# vars.append(variable(name = "LeadingFatJetPt_eta", title= "Leading FatJet #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingFatJetPt_phi", title= "Leading FatJet #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
# vars.append(variable(name = "LeadingFatJetPt_mass", title= "Leading FatJet mass [GeV]", nbins = 10, xmin = 50, xmax=550))
# vars.append(variable(name = "LeadingFatJetPt_msoftdrop", title= "Leading FatJet m_{SD} [GeV]", nbins = 20, xmin = 70, xmax=110))
# vars.append(variable(name = "LeadingMuonPt_pt", title= "Leading Muon p_{T} [GeV]", nbins = 30, xmin = 0, xmax=300))
# vars.append(variable(name = "LeadingMuonPt_eta", title= "Leading Muon #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingMuonPt_phi", title= "Leading Muon #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))
# vars.append(variable(name = "LeadingElectronPt_pt", title= "Leading Electron p_{T} [GeV]", nbins = 30, xmin = 0, xmax=300))
# vars.append(variable(name = "LeadingElectronPt_eta", title= "Leading Electron #eta", nbins = 8, xmin = -4, xmax=4))
# vars.append(variable(name = "LeadingElectronPt_phi", title= "Leading Electron #phi", nbins = 6, xmin = -math.pi, xmax=math.pi))

vars.append(variable(name = "nTightTopMerged",      title= "# Top Candidate Merged",    nbins = 40, xmin = -0.5, xmax=80.5))
vars.append(variable(name = "nTightTopMixed",       title= "# Top Candidate Mixed",     nbins = 40, xmin = -0.5, xmax=80.5))
vars.append(variable(name = "nTightTopResolved",    title= "# Top Candidate Resolved",  nbins = 25, xmin = -0.5, xmax=49.5))
vars.append(variable(name="nXTightTopResolved", title="# Top Candidate Resolved XT", nbins=6, xmin=-0.5, xmax=5.5))
vars.append(variable(name="nXTightTopMixed",    title="# Top Candidate Mixed XT",    nbins=6, xmin=-0.5, xmax=5.5))
vars.append(variable(name="nXTightTopMerged",   title="# Top Candidate Merged XT",   nbins=6, xmin=-0.5, xmax=5.5))
#vars.append(variable(name = "nJet",                 title = "# Jet",                    nbins = 10, xmin = -0.5, xmax=9.5))
#vars.append(variable(name = "nFatJet",              title = "# FatJet",                 nbins = 5,  xmin = -0.5, xmax=4.5))
vars.append(variable(name = "nGoodJet",             title = "# Good Jet",               nbins = 10, xmin = -0.5, xmax=9.5))
vars.append(variable(name = "nGoodFatJet",          title = "# Good FatJet",            nbins = 5,  xmin = -0.5, xmax=4.5))
#vars.append(variable(name = "JetBTagScore",         title = "b-Jet Score",              nbins = 40, xmin = 0,    xmax=1, noUnOvFlowbin = True))
#vars.append(variable(name = "nJetBtagLoose",        title = "# b-Jet (L) ",             nbins = 5,  xmin = -0.5, xmax = 4.5))
#vars.append(variable(name = "nJetBtagMedium",       title = "# b-Jet (M)",              nbins = 5,  xmin = -0.5, xmax = 4.5))
#vars.append(variable(name = "nJetBtagTight",        title = "# b-Jet (T)",              nbins = 5,  xmin = -0.5, xmax = 4.5))
#vars.append(variable(name = "MinDelta_phi", title= "min #Delta #phi", nbins = 18, xmin = 0, xmax = math.pi))
# vars.append(variable(name = "MaxEta_jet", title= "max #eta jet", nbins = 5, xmin = 0, xmax = 5, noUnOvFlowbin=True))
#vars.append(variable(name = "HT_eventHT", title= "event HT", nbins = 20, xmin = 0, xmax = 2000))
# vars.append(variable(name = "run", title= "Run Number", nbins = 5142, xmin = 315251.5, xmax = 320393.5))

#vars.append(variable(name = "MHT", title= "event HT", nbins = 20, xmin = 0, xmax = 2000))
#vars.append(variable(name = "PV_npvsGood", title= "Number of PV", nbins = 25, xmin = -0.5, xmax = 49.5))

#vars.append(variable(name = "TopResolved_TopScore_nominal",     title= "Top Resolved Score",    nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))
#vars.append(variable(name = "TopMixed_TopScore_nominal",        title= "Top Mixed Score",       nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))
#vars.append(variable(name = "TopMerged_TopScore_nominal",       title= "Top Merged Score",      nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))


#vars.append(variable(name = "EventTopCategory", title= "Top Category", nbins = 16, xmin = 0.5, xmax = 16.5))

# vars.append(variable(name = "Top_truth", title= "Top Truth", nbins = 4, xmin = -0.5, xmax = 3.5, MConly = True))
# vars.append(variable(name = "EventTopCategoryWithTruth", title= "Top Category (only true)", nbins = 4, xmin = 0.5, xmax = 4.5, MConly = True))
#vars.append(variable(name = "Top_mass",         title= "Top mass [GeV]", nbins = 30, xmin = 100, xmax=250, noUnOvFlowbin = True))
vars.append(variable(name = "Top_pt",           title= "Top p_{T} [GeV]", nbins = 30, xmin = 100, xmax=1000, noUnOvFlowbin = True))
#vars.append(variable(name = "Top_score",        title= "Top Score", nbins = 40, xmin = 0, xmax=1, noUnOvFlowbin = True))
#vars.append(variable(name = "MT_T",             title= "M_{T} [GeV]", nbins = 30, xmin = 500, xmax=2000, noUnOvFlowbin = True))
# vars.append(variable(name = "FatJet_msoftdrop_nominal", title= "FatJet m_{SD} [GeV]", nbins = 20, xmin = 70, xmax=110))


# vars.append(variable(name = "Top_isolationPtJetsdR04", title= "Top Iso p_{T} (#Delta R=0.4)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationPtJetsdR06", title= "Top Iso p_{T} (#Delta R=0.6)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationPtJetsdR08", title= "Top Iso p_{T} (#Delta R=0.8)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationPtJetsdR12", title= "Top Iso p_{T} (#Delta R=1.2)", nbins = 20, xmin = 0, xmax=2, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR04", title= "Top Iso n_{jet}  (#Delta R=0.4)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR06", title= "Top Iso n_{jet}  (#Delta R=0.6)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR08", title= "Top Iso n_{jet}  (#Delta R=0.8)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))
# vars.append(variable(name = "Top_isolationNJetsdR12", title= "Top Iso n_{jet}  (#Delta R=1.2)", nbins = 11, xmin = -0.5, xmax=10.5, noUnOvFlowbin = True))


#  aggiungere plot per controllare la preselection dei fatjet
#  a bassa ed alto eta



######## 1D variables for histos
vars2D = []
#vars2D.append(variable2D(name = "nTightTopMixedVsnTightTopResolved", xname = "nTightTopMixed", yname = "nTightTopResolved", xtitle = "# of Top Mixed", ytitle = "# of Top Resolved", nxbins = 6, xmin = -0.5, xmax = 5.5, nybins = 6, ymin = -0.5, ymax = 5.5))
vars2D.append(variable2D(name = "nTightTopMixedVsnTightTopMerged", xname = "nTightTopMixed", yname = "nTightTopMerged", xtitle = "# of Top Mixed", ytitle = "# of Top Merged", nxbins = 6, xmin = -0.5, xmax = 5.5, nybins = 6, ymin = -0.5, ymax = 5.5))
#vars2D.append(variable2D(name = "nTightTopResolvedVsnTightTopMerged", xname = "nTightTopResolved", yname = "nTightTopMerged", xtitle = "# of Top Resolved", ytitle = "# of Top Merged", nxbins = 6, xmin = -0.5, xmax = 5.5, nybins = 6, ymin = -0.5, ymax = 5.5))
vars2D.append(variable2D(name="nXTightTopMixedVsnXTightTopMerged", xname="nXTightTopMixed", yname="nXTightTopMerged", xtitle="# Top Mixed XT", ytitle="# Top Merged XT",nxbins=6, xmin=-0.5, xmax=5.5, nybins=6, ymin=-0.5, ymax=5.5))
################## December 2023    
nocut = ""
hemveto = "(isMC || (year != 2018) || (HEMVeto || run<319077.))" 
met_filters = "(Flag_goodVertices && Flag_globalSuperTightHalo2016Filter && Flag_HBHENoiseFilter && Flag_HBHENoiseIsoFilter && Flag_EcalDeadCellTriggerPrimitiveFilter && Flag_BadPFMuonFilter && Flag_ecalBadCalibFilter && Flag_eeBadScFilter)"
hlt_filters = "(HLT_PFMETNoMu120_PFMHTNoMu120_IDTight_PFHT60 || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight || HLT_Ele32_WPTight_Gsf || HLT_Ele115_CaloIdVT_GsfTrkIdT || HLT_Photon200 || HLT_IsoMu24)"
hlt2_filters = "(HLT_PFMET120_PFMHT120_IDTight || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight)"
hlt3_filters = "(HLT_PFMET140_PFMHT140_IDTight || HLT_PFMETNoMu140_PFMHTNoMu140_IDTight)"
metcut = "(MET_pt>250)"
hltmet_filters = "(HLT_PFMETNoMu120_PFMHTNoMu120_IDTight_PFHT60 || HLT_PFMETNoMu120_PFMHTNoMu120_IDTight)"
hltmu_filters = "(HLT_IsoMu24)"
################## January 2024
# TightMuon_Jets_minimumDistance      = "Muon_minDeltaR_fromGoodJets[TightMuon_idx[0]] >= 0.4"
# VetoMuon_Jets_minimumDistance       = "Muon_minDeltaR_fromGoodJets[VetoMuon_idx[0]] >= 0.4"
# TightElectron_Jets_minimumDistance  = "Electron_minDeltaR_fromGoodJets[TightElectron_idx[0]] >= 0.4"
# VetoElectron_Jets_minimumDistance   = "Electron_minDeltaR_fromGoodJets[VetoElectron_idx[0]] >= 0.4"
# singleLep   = "((nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0 && " + TightElectron_Jets_minimumDistance + " && " + VetoElectron_Jets_minimumDistance + ")||(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1 && " + TightMuon_Jets_minimumDistance + " && " + VetoMuon_Jets_minimumDistance + "))"
# singleMu    = "(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1 && " + TightMuon_Jets_minimumDistance + " && " + VetoMuon_Jets_minimumDistance + ")"
# singleE     = "(nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0 && " + TightElectron_Jets_minimumDistance + " && " + VetoElectron_Jets_minimumDistance + ")"
#singleLep   = "((nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0)||(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1))"
singleMu    = "(nTightElectron == 0 && nVetoElectron == 0 && nTightMuon == 1 && nVetoMuon == 1)"
singleE     = "(nTightElectron == 1 && nVetoElectron == 1 && nTightMuon == 0 && nVetoMuon == 0)"
SRPresel    = "PuppiMET_T1_pt_nominal>250 && MinDelta_phi>0.6 && (nVetoElectron==0 && nVetoMuon ==0) && nJetBtagLoose>0"
singleLep  = "((nVetoElectron_tight ==1 && nVetoMuon_tight == 0)||(nVetoElectron_tight ==0 && nVetoMuon_tight == 1))"

# ============================================================
# LEPTON VETO DEFINITIONS
# ============================================================
#
# Four possible selections:
#
# NO           -> no lepton veto
# loose        -> loose lepton veto
# tight        -> tight lepton veto
# looseORtight -> loose OR tight lepton veto
#
# The dictionary values are C++ expressions interpreted
# by ROOT.RDataFrame.Filter().
# ============================================================
"""
lepVetos = {

    "NO": "1",

    "loose": (
        "(nVetoElectron_loose + nVetoMuon_loose == 0)"
    ),

    "tight": (
        "(nVetoElectron_tight + nVetoMuon_tight == 0)"
    ),

    "looseORtight": (
        "(nVetoElectron_looseORtight + "
        "nVetoMuon_looseORtight == 0)"
    )
}
"""
lepVetos = {

    "NO": "1",

    "tight": (
        "(nVetoElectron_tight + nVetoMuon_tight == 0)"
    )
}
# ============================================================
# SIGNAL REGION PRESELECTION WITHOUT LEPTON VETO
# ============================================================
#
# IMPORTANT:
# Do not include any lepton veto here.
# It will be added automatically for each configuration.
# ============================================================

SRBase = (
    "PuppiMET_T1_pt_nominal>250 && "
    "MinDelta_phi>0.6 && "
    "nJetBtagLoose>0"
)

# Keep a veto-free preselection for possible external use.
SRPresel = SRBase


# ============================================================
# SIGNAL REGIONS WITHOUT LEPTON VETO
# ============================================================
#
# Define each signal region only once.
# All veto configurations will be generated automatically.
# ============================================================

SRregions = {

    # --------------------------------------------------------
    # Inclusive signal regions
    # --------------------------------------------------------

    "SR":
        SRBase,

    "SR0fjets":
        SRBase + " && nForwardJet==0",

    "SRatleast1fjets":
        SRBase + " && nForwardJet>0",


    "SR0Res":   SRBase + " && nTightTopResolved == 0",
    "SR1Res":   SRBase + " && nTightTopResolved == 1",
    "SR2Res":   SRBase + " && nTightTopResolved == 2",
    "SRge2Res": SRBase + " && nTightTopResolved >= 2",
    "SRgt2Res": SRBase + " && nTightTopResolved > 2",


    "SR0Res0fjets":   SRBase + " && nTightTopResolved == 0" + " && nForwardJet==0",
    "SR1Res0fjets":   SRBase + " && nTightTopResolved == 1" + " && nForwardJet==0",
    "SR2Res0fjets":   SRBase + " && nTightTopResolved == 2" + " && nForwardJet==0",
    "SRge2Res0fjets": SRBase + " && nTightTopResolved >= 2" + " && nForwardJet==0",
    "SRgt2Res0fjets": SRBase + " && nTightTopResolved > 2" + " && nForwardJet==0",



    "SR0Resatleast1fjets":   SRBase + " && nTightTopResolved == 0" + "&& nForwardJet>0",
    "SR1Resatleast1fjets":   SRBase + " && nTightTopResolved == 1" + "&& nForwardJet>0",
    "SR2Resatleast1fjets":   SRBase + " && nTightTopResolved == 2" + "&& nForwardJet>0",
    "SRge2Resatleast1fjets": SRBase + " && nTightTopResolved >= 2" + "&& nForwardJet>0",
    "SRgt2Resatleast1fjets": SRBase + " && nTightTopResolved > 2"  + "&& nForwardJet>0",



    # --------------------------------------------------------
    # # Tight non XT Top - Resolved (category 4)
    # --------------------------------------------------------

    "SRTopRes":
    SRBase + " && EventTopCategory==4",

    "SRTopRes0fjets":
    SRBase + " && EventTopCategory==4 && nForwardJet==0",

    "SRTopResatleast1fjets":
    SRBase + " && EventTopCategory==4 && nForwardJet>0",

    # --------------------------------------------------------
    # Tight non XT Top - Mixed (category 5)
    # --------------------------------------------------------

    "SRTopMix":
        SRBase + " && EventTopCategory==5",

    "SRTopMix0fjets":
        SRBase + " && EventTopCategory==5 && nForwardJet==0",

    "SRTopMixatleast1fjets":
        SRBase + " && EventTopCategory==5 && nForwardJet>0",

    # --------------------------------------------------------
    # Tight non XT Top - Merged (category 6)
    # --------------------------------------------------------

    "SRTopMer":
        SRBase + " && EventTopCategory==6",

    "SRTopMer0fjets":
        SRBase + " && EventTopCategory==6 && nForwardJet==0",

    "SRTopMeratleast1fjets":
        SRBase + " && EventTopCategory==6 && nForwardJet>0",

    # --------------------------------------------------------
    # Inclusive Tight non XT Top (categories 4, 5, 6)
    # --------------------------------------------------------

    "SRTop":
        SRBase + " && EventTopCategory>=4 && EventTopCategory<=6",

    "SRTop0fjets":
        SRBase + " && EventTopCategory>=4 && EventTopCategory<=6 && nForwardJet==0",

    "SRTopatleast1fjets":
        SRBase + " && EventTopCategory>=4 && EventTopCategory<=6 && nForwardJet>0",


    # --------------------------------------------------------
    # # Inclusive Loose non Tight Top (categories 7, 8, 9)
    # --------------------------------------------------------

    "SRTopLoose":
        SRBase + " && EventTopCategory>=7 && EventTopCategory<=9",

    "SRTop0fjetsLoose":
        SRBase + " && EventTopCategory>=7 && EventTopCategory<=9 && nForwardJet==0",

    "SRTopatleast1fjetsLoose":
        SRBase + " && EventTopCategory>=7 && EventTopCategory<=9 && nForwardJet>0",

    # --------------------------------------------------------
    # Loose non Tight Top - Resolved (category 7)
    # --------------------------------------------------------

    "SRTopResLoose":
        SRBase + " && EventTopCategory==7",

    "SRTop0fjetsResLoose":
        SRBase + " && EventTopCategory==7 && nForwardJet==0",

    "SRTopatleast1fjetsResLoose":
        SRBase + " && EventTopCategory==7 && nForwardJet>0",


    # --------------------------------------------------------
    # # Loose non Tight Top - Mixed (category 8)
    # --------------------------------------------------------

    "SRTopMixLoose":
        SRBase + " && EventTopCategory==8",

    "SRTop0fjetsMixLoose":
        SRBase + " && EventTopCategory==8 && nForwardJet==0",

    "SRTopatleast1fjetsMixLoose":
        SRBase + " && EventTopCategory==8 && nForwardJet>0",


    # --------------------------------------------------------
    # # Loose non Tight Top - Merged (category 9)
    # --------------------------------------------------------

    "SRTopMerLoose":
        SRBase + " && EventTopCategory==9",

    "SRTop0fjetsMerLoose":
        SRBase + " && EventTopCategory==9 && nForwardJet==0",

    "SRTopatleast1fjetsMerLoose":
        SRBase + " && EventTopCategory==9 && nForwardJet>0",


    # Extra-tight Top - Resolved (category 1)

    "SRTopResXT":
        SRBase + " && EventTopCategory==1",

    "SRTop0fjetsResXT":
        SRBase + " && EventTopCategory==1 && nForwardJet==0",

    "SRTopatleast1fjetsResXT":
        SRBase + " && EventTopCategory==1 && nForwardJet>0",
    

    # Extra-tight Top - Mixed (category 2)

    "SRTopMixXT":
        SRBase + " && EventTopCategory==2",

    "SRTop0fjetsMixXT":
        SRBase + " && EventTopCategory==2 && nForwardJet==0",

    "SRTopatleast1fjetsMixXT":
        SRBase + " && EventTopCategory==2 && nForwardJet>0",

    # Extra-tight Top - Merged (category 3)

    "SRTopMerXT":
        SRBase + " && EventTopCategory==3",

    "SRTop0fjetsMerXT":
        SRBase + " && EventTopCategory==3 && nForwardJet==0",

    "SRTopatleast1fjetsMerXT":
        SRBase + " && EventTopCategory==3 && nForwardJet>0",
    
        # Inclusive Extra-tight Top (categories 1, 2, 3)

    "SRTopXT":
        SRBase + " && EventTopCategory>=1 && EventTopCategory<=3",

    "SRTop0fjetsXT":
        SRBase + " && EventTopCategory>=1 && EventTopCategory<=3 && nForwardJet==0",

    "SRTopatleast1fjetsXT":
        SRBase + " && EventTopCategory>=1 && EventTopCategory<=3 && nForwardJet>0",


   # --------------------------------------------------------
    # # Extra tight 2 Top - Resolved (category 10)
    # --------------------------------------------------------

    "SR2TopResXT":
        SRBase + " && EventTopCategory==10",

    "SR2Top0fjetsResXT":
        SRBase + " && EventTopCategory==10 && nForwardJet==0",

    "SR2Topatleast1fjetsResXT":
        SRBase + " && EventTopCategory==10 && nForwardJet>0",

  # --------------------------------------------------------
    # # Extra tight 2 Top - Mixed (category 11)
    # --------------------------------------------------------
    "SR2TopMixXT":
        SRBase + " && EventTopCategory==11",

    "SR2Top0fjetsMixXT":
        SRBase + " && EventTopCategory==11 && nForwardJet==0",

    "SR2Topatleast1fjetsMixXT":
        SRBase + " && EventTopCategory==11 && nForwardJet>0",

 # --------------------------------------------------------
    # # Extra tight 2 Top - Merged (category 12)
    # --------------------------------------------------------
    "SR2TopMerXT":
        SRBase + " && EventTopCategory==12",

    "SR2Top0fjetsMerXT":
        SRBase + " && EventTopCategory==12 && nForwardJet==0",

    "SR2Topatleast1fjetsMerXT":
        SRBase + " && EventTopCategory==12 && nForwardJet>0",

 # --------------------------------------------------------
    # # Extra tight 2 Top - Inclusive
    # --------------------------------------------------------


    "SR2TopXT":
        SRBase + " && EventTopCategory>=10 && EventTopCategory<=12",

    "SR2Top0fjetsXT":
        SRBase + " && EventTopCategory>=10 && EventTopCategory<=12 && nForwardJet==0",

    "SR2Topatleast1fjetsXT":
        SRBase + " && EventTopCategory>=10 && EventTopCategory<=12 && nForwardJet>0",

# aggiunte

   # --------------------------------------------------------
    # # Tight not Extra tight 2 Top - Resolved (category 10)
    # --------------------------------------------------------

    "SR2TopRes":
        SRBase + " && EventTopCategory==13",

    "SR2Top0fjetsRes":
        SRBase + " && EventTopCategory==13 && nForwardJet==0",

    "SR2Topatleast1fjetsRes":
        SRBase + " && EventTopCategory==13 && nForwardJet>0",

  # --------------------------------------------------------
    # #  Tight not Extra tight 2 Top - Mixed (category 11)
    # --------------------------------------------------------
    "SR2TopMix":
        SRBase + " && EventTopCategory==14",

    "SR2Top0fjetsMix":
        SRBase + " && EventTopCategory==14 && nForwardJet==0",

    "SR2Topatleast1fjetsMix":
        SRBase + " && EventTopCategory==14 && nForwardJet>0",

 # --------------------------------------------------------
    # #  Tight not Extra tight 2 Top - Merged (category 12)
    # --------------------------------------------------------
    "SR2TopMer":
        SRBase + " && EventTopCategory==15",

    "SR2Top0fjetsMer":
        SRBase + " && EventTopCategory==15 && nForwardJet==0",

    "SR2Topatleast1fjetsMer":
        SRBase + " && EventTopCategory==15 && nForwardJet>0",

 # --------------------------------------------------------
    # #  Tight not Extra tight 2 Top - Inclusive
    # --------------------------------------------------------


    "SR2Top":
        SRBase + " && EventTopCategory>=13 && EventTopCategory<=15",

    "SR2Top0fjets":
        SRBase + " && EventTopCategory>=13 && EventTopCategory<=15 && nForwardJet==0",

    "SR2Topatleast1fjets":
        SRBase + " && EventTopCategory>=13 && EventTopCategory<=15 && nForwardJet>0",

    # --------------------------------------------------------
    # AH CONTROL REGION
    # --------------------------------------------------------

    "AH":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi<0.6 && "
        "nJetBtagLoose>0",

    "AHTight":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi<0.6 && "
        "nJetBtagLoose>0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",

    "AHLoose":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi<0.6 && "
        "nJetBtagLoose>0 && "
        "EventTopCategory>=7 && EventTopCategory<=9",

    "AHXT":
    "PuppiMET_T1_pt_nominal>250 && "
    "MinDelta_phi<0.6 && "
    "nJetBtagLoose>0 && "
    "EventTopCategory>=1 && EventTopCategory<=3",

    #2 Tops

    "AH2TopXT":
    "PuppiMET_T1_pt_nominal>250 && "
    "MinDelta_phi<0.6 && "
    "nJetBtagLoose>0 && "
    "EventTopCategory>=10 && EventTopCategory<=12",

    #2 Tops tight not xt

    "AH2Top":
    "PuppiMET_T1_pt_nominal>250 && "
    "MinDelta_phi<0.6 && "
    "nJetBtagLoose>0 && "
    "EventTopCategory>=13 && EventTopCategory<=15",

    # --------------------------------------------------------
    # SINGLE LEPTON CONTROL REGION
    # --------------------------------------------------------

    "SL":
        singleLep +
        " && nJetBtagLoose>0 && "
        "PuppiMET_T1_pt_nominal>250",


    "SLTight":
        "PuppiMET_T1_pt_nominal>250 && " + singleLep +
        " && nJetBtagLoose>0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",

    "SLLoose":
        "PuppiMET_T1_pt_nominal>250 && " + singleLep +
        " && nJetBtagLoose>0 && "
        "EventTopCategory>=7 && EventTopCategory<=9",

    "SLXT":
    "PuppiMET_T1_pt_nominal>250 && " + singleLep +
    " && nJetBtagLoose>0 && "
    "EventTopCategory>=1 && EventTopCategory<=3",

    #2 Top

    "SL2TopXT":
    "PuppiMET_T1_pt_nominal>250 && " + singleLep +
    " && nJetBtagLoose>0 && "
    "EventTopCategory>=10 && EventTopCategory<=12",

    #2 Top tight not xt

    "SL2Top":
    "PuppiMET_T1_pt_nominal>250 && " + singleLep +
    " && nJetBtagLoose>0 && "
    "EventTopCategory>=13 && EventTopCategory<=15",

    # --------------------------------------------------------
    # W CONTROL REGION
    # --------------------------------------------------------

    "AH1lWR":
        singleLep +
        " && nGoodJet>=3 && "
        "MT<=140 && "
        "nJetBtagLoose==0 && "
        "PuppiMET_T1_pt_nominal>250",


    "AH1lWRTight":
        "PuppiMET_T1_pt_nominal>250 && " + singleLep +
        " && nGoodJet>=3 && "
        "MT<=140 && "
        "nJetBtagLoose==0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",

    "AH1lWRLoose":
        "PuppiMET_T1_pt_nominal>250 && " + singleLep +
        " && nGoodJet>=3 && "
        "MT<=140 && "
        "nJetBtagLoose==0 && "
        "EventTopCategory>=7 && EventTopCategory<=9",

    "AH1lWRXT":
    "PuppiMET_T1_pt_nominal>250 && " + singleLep +
    " && nGoodJet>=3 && "
    "MT<=140 && "
    "nJetBtagLoose==0 && "
    "EventTopCategory>=1 && EventTopCategory<=3",

    #2 Top

    "AH1lWR2TopXT":
    "PuppiMET_T1_pt_nominal>250 && " + singleLep +
    " && nGoodJet>=3 && "
    "MT<=140 && "
    "nJetBtagLoose==0 && "
    "EventTopCategory>=10 && EventTopCategory<=12",

    #2 Top tight not xt

    "AH1lWR2Top":
    "PuppiMET_T1_pt_nominal>250 && " + singleLep +
    " && nGoodJet>=3 && "
    "MT<=140 && "
    "nJetBtagLoose==0 && "
    "EventTopCategory>=13 && EventTopCategory<=15",

    # --------------------------------------------------------
    # Z CONTROL REGION
    # --------------------------------------------------------

    "AH0lZR":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi>2.5 && "
        "nJetBtagLoose==0",


    "AH0lZRTight":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi>2.5 && "
        "nJetBtagLoose==0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",

    "AH0lZRLoose":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi>2.5 && "
        "nJetBtagLoose==0 && "
        "EventTopCategory>=7 && EventTopCategory<=9",


    "AH0lZRXT":
    "PuppiMET_T1_pt_nominal>250 && "
    "MinDelta_phi>2.5 && "
    "nJetBtagLoose==0 && "
    "EventTopCategory>=1 && EventTopCategory<=3",

    #2 Top

    "AH0lZR2TopXT":
    "PuppiMET_T1_pt_nominal>250 && "
    "MinDelta_phi>2.5 && "
    "nJetBtagLoose==0 && "
    "EventTopCategory>=10 && EventTopCategory<=12",

    #2 Top tight not xt

    "AH0lZR2Top":
    "PuppiMET_T1_pt_nominal>250 && "
    "MinDelta_phi>2.5 && "
    "nJetBtagLoose==0 && "
    "EventTopCategory>=13 && EventTopCategory<=15",
}
# ============================================================
# CONTROL REGIONS
# ============================================================
#
# These regions are kept unchanged with respect to the
# original code.
#
# The automatic lepton veto loop will be applied only
# to the Signal Regions.
# ============================================================
regions = {}
"""
regions = {

    # --------------------------------------------------------
    # AH CONTROL REGION
    # --------------------------------------------------------

    "AH":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi<0.6 && "
        "(nVetoMuon+nVetoElectron)==0 && "
        "nJetBtagLoose>0",

    "AHTight":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi<0.6 && "
        "(nVetoMuon+nVetoElectron)==0 && "
        "nJetBtagMedium>0 && "
        "EventTopCategory>=1 && EventTopCategory<=3",

    "AHLoose":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi<0.6 && "
        "(nVetoMuon+nVetoElectron)==0 && "
        "nJetBtagMedium>0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",


    # --------------------------------------------------------
    # SINGLE LEPTON CONTROL REGION
    # --------------------------------------------------------

    "SL":
        singleLep +
        " && nJetBtagLoose>0 && "
        "PuppiMET_T1_pt_nominal>250",

    "SLTight":
        singleLep +
        " && nJetBtagMedium>0 && "
        "EventTopCategory>=1 && EventTopCategory<=3",

    "SLLoose":
        singleLep +
        " && nJetBtagMedium>0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",


    # --------------------------------------------------------
    # W CONTROL REGION
    # --------------------------------------------------------

    "AH1lWR":
        singleLep +
        " && nGoodJet>=3 && "
        "MT<=140 && "
        "nJetBtagLoose==0 && "
        "PuppiMET_T1_pt_nominal>250",

    "AH1lWRTight":
        singleLep +
        " && nGoodJet>=3 && "
        "MT<=140 && "
        "nJetBtagMedium==0 && "
        "EventTopCategory>=1 && EventTopCategory<=3",

    "AH1lWRLoose":
        singleLep +
        " && nGoodJet>=3 && "
        "MT<=140 && "
        "nJetBtagMedium==0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",


    # --------------------------------------------------------
    # Z CONTROL REGION
    # --------------------------------------------------------

    "AH0lZR":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi>2.5 && "
        "(nVetoMuon+nVetoElectron)==0 && "
        "nJetBtagLoose==0",

    "AH0lZRTight":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi>2.5 && "
        "(nVetoMuon+nVetoElectron)==0 && "
        "nJetBtagLoose==0 && "
        "EventTopCategory>=1 && EventTopCategory<=3",

    "AH0lZRLoose":
        "PuppiMET_T1_pt_nominal>250 && "
        "MinDelta_phi>2.5 && "
        "(nVetoMuon+nVetoElectron)==0 && "
        "nJetBtagLoose==0 && "
        "EventTopCategory>=4 && EventTopCategory<=6",
}
"""


# ============================================================
# AUTOMATIC SIGNAL REGION GENERATION
# ============================================================
#
# For every signal region, generate four versions:
#
#   _NO_lepVeto
#   _loose_lepVeto
#   _tight_lepVeto
#   _looseORtight_lepVeto
#
# Example:
#
#   SRTop_NO_lepVeto
#   SRTop_loose_lepVeto
#   SRTop_tight_lepVeto
#   SRTop_looseORtight_lepVeto
#
# ============================================================

for vetoName, vetoCut in lepVetos.items():

    for regionName, regionCut in SRregions.items():

        newRegionName = f"{regionName}_{vetoName}_lepVeto"

        newRegionCut = f"({regionCut}) && ({vetoCut})"

        regions[newRegionName] = newRegionCut


# ============================================================
# OPTIONAL CHECKS
# ============================================================
#
# Uncomment these lines to inspect the generated regions.
# ============================================================

# print("Number of base signal regions:", len(SRregions))
# print("Number of veto configurations:", len(lepVetos))
# print("Total number of generated SR:", len(SRregions) * len(lepVetos))
# print("Total number of regions (SR + CR):", len(regions))
#
# for regionName, regionCut in regions.items():
#     print(regionName, ":", regionCut)
