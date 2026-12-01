import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta

st.set_page_config(page_title="NSE Multi-Sector Breadth Terminal", layout="wide")

st.markdown("""
    <style>
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 1rem;
        }
    </style>
""", unsafe_allow_html=True)

st.sidebar.header("🎯 Terminal Controls")

if st.sidebar.button("🔄 Clear Cache & Refresh Terminal"):
    st.cache_data.clear()
    st.toast("Cache Cleared! Fetching Fresh Multi-Sector NSE Data...", icon="🚀")

# LARGE SCALE SECTOR MAPPING (180+ Tickers for high data density and absolute smoothness)
SECTOR_MAP = {
    "Nifty MidSmall Top Dynamic Mix": [
        'KALYANKJIL.NS', 'IIFL.NS', 'COCHINSHIP.NS', 'NETWEB.NS', 'SWIGGY.NS', 'MCX.NS',
        'WAAREEENER.NS', 'LAURUSLABS.NS', 'GROWW.NS', 'TDPOWERSYS.NS', 'SAILIFE.NS', 'HINDPETRO.NS',
        'ENGINERSIN.NS', 'LENSKART.NS', 'RVNL.NS', 'PAYTM.NS', 'SAIL.NS', 'DIXON.NS',
        'MEESHO.NS', 'STLTECH.NS', 'YESBANK.NS', 'INDUSINDBK.NS', 'DATAPATTNS.NS', 'POLICYBZR.NS',
        'FEDERALBNK.NS', 'BANDHANBNK.NS', 'CDSL.NS', 'BANKINDIA.NS', 'FORCEMOT.NS', 'IRCTC.NS',
        'INDHOTEL.NS', 'SUNTV.NS', 'HFCL.NS', 'AUBANK.NS', 'GVT&D.NS', 'HEROMOTOCO.NS',
        'MAHABANK.NS', 'ATHERENERG.NS', 'BHEL.NS', 'IREDA.NS', 'RBLBANK.NS', 'HUDCO.NS',
        'CGCL.NS', 'UPL.NS', 'SYRMA.NS', 'NAVINFLUOR.NS', 'PINELABS.NS', 'FINCABLES.NS',
        'KIRLOSENG.NS', 'MOTILALOFS.NS', 'EXIDEIND.NS', 'IDFCFIRSTB.NS', 'HINDCOPPER.NS', 'CUPID.NS',
        'TITAGARH.NS', 'MRF.NS', 'CHENNPETRO.NS', 'PIIND.NS', 'ACUTAAS.NS', 'SUZLON.NS',
        'BDL.NS', 'LUPIN.NS', 'GMRAIRPORT.NS', 'MTARTECH.NS', 'AMBER.NS', 'ASHOKLEY.NS',
        'LICI.NS', 'GRANULES.NS', 'KAYNES.NS', 'COFORGE.NS', 'PERSISTENT.NS', 'KAJARIACER.NS',
        'INDIANB.NS', 'MANKIND.NS', 'APARINDS.NS', 'AUROPHARMA.NS', 'MARICO.NS', 'IFCI.NS',
        'AEGISLOG.NS', 'BBOX.NS', 'BEML.NS', 'NYKAA.NS', 'NATIONALUM.NS', 'UNOMINDA.NS',
        'WHIRLPOOL.NS', 'IRCON.NS', 'VOLTAS.NS', 'IGIL.NS', 'CYIENT.NS', 'WELCORP.NS',
        'NAM-INDIA.NS', 'ZEEL.NS', 'PHOENIXLTD.NS', 'GLAND.NS', 'APTUS.NS', 'KARURVYSYA.NS',
        'GRSE.NS', 'HEGAM.NS', 'AZAD.NS', 'APLAPOLLO.NS', 'RKFORGE.NS', 'BHARATFORG.NS',
        'SUPREMEIND.NS', 'OFSS.NS', 'PETRONET.NS', 'LODHA.NS', 'OLAELEC.NS', 'RECLTD.NS',
        'SONACOMS.NS', 'SAGILITY.NS', 'REDINGTON.NS', 'UNITDSPR.NS', 'GLENMARK.NS', 'HBLENGINE.NS',
        'CAMS.NS', 'ANGELONE.NS', 'OLECTRA.NS', 'GESHIP.NS', 'RRKABEL.NS', 'CARTRADE.NS',
        'RPOWER.NS', 'KEC.NS', 'TATACOMM.NS', 'INDUSTOWER.NS', 'AARTIIND.NS', 'CPPLUS.NS',
        'NMDC.NS', 'MANAPPURAM.NS', 'AVANTIFEED.NS', 'MRPL.NS', 'NHPC.NS', '360ONE.NS',
        'WELSPUNLIV.NS', 'NEULANDLAB.NS', 'PATANJALI.NS', 'ANANTRAJ.NS', 'MPHASIS.NS', 'SANSERA.NS',
        'LICHSGFIN.NS', 'RADICO.NS', 'BELRISE.NS', 'HOMEFIRST.NS', 'TIINDIA.NS', 'OIL.NS',
        'DELHIVERY.NS', 'PREMIERENE.NS', 'CUB.NS', 'NBCC.NS', 'NCC.NS', 'WOCKPHARMA.NS',
        'KPITTECH.NS', 'GODREJPROP.NS', 'BIOCON.NS', 'CROMPTON.NS', 'KEI.NS', 'PVRINOX.NS',
        'THERMAX.NS', 'AAVAS.NS', 'JWL.NS', 'SCI.NS', 'CENTRALBK.NS', 'ICICIAMC.NS',
        'RAILTEL.NS', 'KFINTECH.NS', 'SHYAMMETL.NS', 'NAUKRI.NS', 'ASTRAL.NS', 'JUBLFOOD.NS',
        'HDBFS.NS', 'MFSL.NS', 'APOLLOTYRE.NS', 'ASTERDM.NS', 'JSWENERGY.NS', 'PPLPHARMA.NS',
        'ABCAPITAL.NS', 'SAMMAANCAP.NS', 'SHREECEM.NS', 'TATAELXSI.NS', 'ICICIGI.NS', 'IDBI.NS',
        'NUVAMA.NS', 'LALPATHLAB.NS', 'IEX.NS', 'J&KBANK.NS', 'TARIL.NS', 'URBANCO.NS',
        'VMM.NS', 'PRESTIGE.NS', 'LTF.NS', 'JPPOWER.NS', 'SBICARD.NS', 'DABUR.NS',
        'TTML.NS', 'PGEL.NS', 'HAVELLS.NS', 'OBEROIRLTY.NS', 'PFOCUS.NS', 'FORTIS.NS',
        'JYOTICNC.NS', 'CMPDI.NS', 'IRB.NS', 'PAGEIND.NS', 'HONASA.NS', 'COLPAL.NS',
        'PIRAMALFIN.NS', 'EMMVEE.NS', 'TEJASNET.NS', 'JSWINFRA.NS', 'SJVN.NS', 'COROMANDEL.NS',
        'GALLANTT.NS', 'INOXWIND.NS', 'LGEINDIA.NS', 'COHANCE.NS', 'ATGL.NS', 'M&MFIN.NS',
        'HSCL.NS', 'JKTYRE.NS', 'PTCIL.NS', 'ARE&M.NS', 'GRAVITA.NS', 'GMDCLTD.NS',
        'ITCHOTELS.NS', 'BSOFT.NS', 'TENNIND.NS', 'ALKEM.NS', 'IOB.NS', 'LLOYDSME.NS',
        'CONCOR.NS', 'NATCOPHARM.NS', 'POONAWALLA.NS', 'GLAXO.NS', 'UCOBANK.NS', 'CEATLTD.NS',
        'PWL.NS', 'FRACTAL.NS', 'AEGISVOPAK.NS', 'ICICILIFE.NS', 'PARADEEP.NS', 'FIVESTAR.NS',
        'MGL.NS', 'CASTROLIND.NS', 'TECHNOE.NS', 'DEEPAKFERT.NS', 'VEDPOWER.NS', 'LEMONTREE.NS',
        'RHIM.NS', 'ZENTEC.NS', 'TATACHEM.NS', 'EMCURE.NS', 'GODFRYPHLP.NS', 'BLUESTARCO.NS',
        'ASAHIINDIA.NS', 'EMBASSY.NS', 'PNBHOUSING.NS', 'GODREJIND.NS', 'TEGA.NS', 'RITES.NS',
        'CHOICEIN.NS', 'ANANDRATHI.NS', 'AJANTPHARM.NS', 'IPCALAB.NS', 'AIAENG.NS', 'TATATECH.NS',
        'JBMA.NS', 'GRAPHITE.NS', 'ANTHEM.NS', 'CHAMBLFERT.NS', 'JMFINANCIL.NS', 'AFFLE.NS',
        'THANGAMAYL.NS', 'LTTS.NS', 'BAJAJHFL.NS', 'FSL.NS', 'MEDANTA.NS', 'IKS.NS',
        'JUBLINGREA.NS', 'NLCINDIA.NS', 'JSL.NS', 'NTPCGREEN.NS', 'ABDL.NS', 'RUBICON.NS',
        'FIRSTCRY.NS', 'BLS.NS', 'AWL.NS', 'ONESOURCE.NS', 'CESC.NS', 'SYNGENE.NS',
        'DALBHARAT.NS', 'ZENSARTECH.NS', 'PRIVISCL.NS', 'CRAFTSMAN.NS', 'TATAINVEST.NS', 'ANURAS.NS',
        'VOGL.NS', 'AETHER.NS', 'BALKRISIND.NS', 'JSWCEMENT.NS', 'LINDEINDIA.NS', 'KPRMILL.NS',
        'ACE.NS', 'GPIL.NS', 'BHARTIHEXA.NS', 'VISL.NS', 'INTELLECT.NS', 'NAVA.NS',
        'ESCORTS.NS', 'FLUOROCHEM.NS', 'CLEANMAX.NS', 'MMTC.NS', 'EMAMILTD.NS', 'USHAMART.NS',
        'CREDITACC.NS', 'SIGNATURE.NS', 'CAPLIPOINT.NS', 'GABRIEL.NS', 'ACMESOLAR.NS', 'NSLNISP.NS',
        'CCL.NS', 'NH.NS', 'DEEPAKNTR.NS', 'BALRAMCHIN.NS', 'ELECON.NS', 'TRITURBINE.NS',
        'PCBL.NS', 'TORNTPOWER.NS', 'CHOLAHLDNG.NS', 'ATUL.NS', 'SRF.NS', 'SUMICHEM.NS',
        'ENDURANCE.NS', 'MSUMI.NS', 'ABBOTINDIA.NS', 'CRISIL.NS', 'ACC.NS', 'BERGEPAINT.NS',
        'GICRE.NS', 'HONAUT.NS', 'INOXINDIA.NS', 'ECLERX.NS', 'EIHOTEL.NS', 'BHARATCOAL.NS',
        'CONCORDBIO.NS', 'SCHNEIDER.NS', 'SCHAEFFLER.NS', 'NIACL.NS', 'TRIDENT.NS', 'BRIGADE.NS',
        'JKCEMENT.NS', 'CANFINHOME.NS', 'EIDPARRY.NS', 'AIIL.NS', 'ABREL.NS', 'KPIL.NS',
        'CLEAN.NS', 'VIJAYA.NS', 'UBL.NS', 'SUNDARMFIN.NS', 'CEMPRO.NS', 'JAINREC.NS',
        'SWANCORP.NS', 'BATAINDIA.NS', 'SOBHA.NS', 'JINDALSAW.NS', 'KIMS.NS', 'STARHEALTH.NS',
        'ABSLAMC.NS', 'DEVYANI.NS', 'CIEINDIA.NS', 'AFCONS.NS', 'ELGIEQUIP.NS', 'RAINBOW.NS',
        'SARDAEN.NS', 'MINDACORP.NS', 'IGL.NS', 'ITI.NS', 'VTL.NS', 'FACT.NS',
        'SHRIPISTON.NS', 'ZFCVINDIA.NS', 'CARBORUNIV.NS', 'INDIACEM.NS', 'KIRLOSBROS.NS', 'AADHARHFC.NS',
        'INDIAMART.NS', 'UTIAMC.NS', 'HEXT.NS', 'KSB.NS', 'LTFOODS.NS', 'ZYDUSWELL.NS',
        'TIMKEN.NS', 'DOMS.NS', 'TBOTEK.NS', 'RAMCOCEM.NS', 'GILLETTE.NS', 'NUVOCO.NS',
        'POLYMED.NS', 'CANHLIFE.NS', 'BIRET.NS', 'BAGMANE.NS'
    ],
    "IT (Information Technology)": ['TCS.NS', 'INFY.NS', 'WIPRO.NS', 'HCLTECH.NS', 'TECHM.NS', 'PERSISTENT.NS', 'COFORGE.NS', 'KPITTECH.NS', 'TATAELXSI.NS', 'MPHASIS.NS', 'BSOFT.NS', 'LTIM.NS', 'LTTS.NS', 'CYIENT.NS', 'SONATSOFTW.NS', 'ZENSARTECH.NS'],
    "Auto & Ancillaries": ['TATAMOTORS.NS', 'MARUTI.NS', 'M&M.NS', 'HEROMOTOCO.NS', 'BAJAJ-AUTO.NS', 'EICHERMOT.NS', 'BALKRISIND.NS', 
                       'MRF.NS', 'APOLLOTYRE.NS', 'JKTYRE.NS', 'CEAT.NS', 'EXIDEIND.NS', 'ARE&M.NS', 'TIINDIA.NS', 'SONACOMS.NS', 
                       'BHARATFORG.NS', 'TVSMOTOR.NS', 'MOTHERSON.NS', 'UNOMINDA.NS', 'ASHOKLEY.NS', 'TMPV.NS', 'BOSCHLTD.NS', 'HYUNDAI.NS'],
    "Metal & Mining": ['TATASTEEL.NS', 'JSWSTEEL.NS', 'HINDALCO.NS', 'NATIONALUM.NS', 'SAIL.NS', 'NMDC.NS', 'VEDL.NS', 'JINDALSTEL.NS', 'SHYAMMETL.NS', 'APLAPOLLO.NS', 'HINDZINC.NS', 'WELCORP.NS'],
    "Healthcare & Pharma": ['SUNPHARMA.NS', 'CIPLA.NS', 'DRREDDY.NS', 'DIVISLAB.NS', 'APOLLOHOSP.NS', 'GLENMARK.NS', 
                        'PPLPHARMA.NS', 'LUPIN.NS', 'AUROPHARMA.NS', 'BIOCON.NS', 'MAXHEALTH.NS', 'MANKIND.NS', 'TORNTPHARM.NS', 
                        'ALKEM.NS', 'IPCALAB.NS', 'LAURUSLABS.NS', 'ZYDUSLIFE.NS', 'GLAND.NS', 'FORTIS.NS', 'ABBOTINDIA.NS', 'KIMS.NS'],
    "Realty (Real Estate)": ['DLF.NS', 'GODREJPROP.NS', 'OBEROIRLTY.NS', 'LODHA.NS', 'PRESTIGE.NS', 'SOBHA.NS', 'BRIGADE.NS', 'NBCC.NS', 'PHOENIXLTD.NS', 'MAHINDSL.NS', 'SUNTECK.NS', 'INDIBULLS.NS'],
    "Defence & Aerospace": ['HAL.NS', 'BEL.NS', 'BDL.NS', 'MAZDOCK.NS', 'GRSE.NS', 'COCHINSHIP.NS', 'DATAPATTNS.NS', 'BEML.NS', 
                        'MTARTECH.NS', 'SOLARINDS.NS', 'AVANTEL.NS', 'ZENTEC.NS', 'APOLLO.NS', 'BHARATFORG.NS', 'ASTRAMICRO.NS', 
                        'UNIMECH.NS', 'PARAS.NS', 'AEQUS.NS', 'MIDHANI.NS', 'SIGMAADV.NS', 'AXISCADES.NS', 'CENTUM.NS', 'DYNAMATECH.NS'],
    "Tourism, Hotels & Aviation": ['INDIGO.NS', 'IHCL.NS', 'IRCTC.NS', 'EIHOTEL.NS', 'LEMONTREE.NS', 'SPICEJET.NS', 'THOMASCOOK.NS', 'VIPIND.NS', 'YATRA.NS'],
    "Chemicals & Fertilizers": ['TATACHEM.NS', 'SRF.NS', 'DEEPAKNTR.NS', 'UPL.NS', 'PIIND.NS', 'NAVINFLUOR.NS', 'FLUOROCHEM.NS', 
                            'CHAMBLFERT.NS', 'GNFC.NS', 'ATUL.NS', 'AARTIIND.NS', 'COROMANDEL.NS', 'PIDILITIND.NS', 'SOLARINDS.NS', 
                            'DEEPAKFERT.NS', 'HSCL.NS', 'JUBLINGREA.NS', 'SWANCORP.NS', 'LINDEINDIA.NS', 'PCBL.NS', 'SUMICHEM.NS'],
    "Oil & Gas / Energy": ['RELIANCE.NS', 'ONGC.NS', 'BPCL.NS', 'OIL.NS', 'GAIL.NS', 'IOC.NS', 'HPCL.NS', 'PETRONET.NS', 'IGL.NS', 'MGL.NS', 'NTPC.NS', 'POWERGRID.NS', 'ADANIGREEN.NS', 'TATAPOWER.NS'],
    "Capital Markets & Exchanges": ['MCX.NS', 'BSE.NS', 'CDSL.NS', 'CAMS.NS', 'IEX.NS', 'KFINTECH.NS', 'ANGELONE.NS', 'MOTILALOFS.NS', 'ANANDRATHI.NS', 'GEOJITFSL.NS'],
    "Finance & Banking (BFSI)": ['HDFCBANK.NS', 'ICICIBANK.NS', 'SBI.NS', 'AXISBANK.NS', 'KOTAKBANK.NS', 'INDUSINDBK.NS', 'RECLTD.NS', 'PFC.NS', 'CHOLAFIN.NS', 'LICHSGFIN.NS', 'IRFC.NS', 'POONAWALLA.NS', 'JMFINANCE.NS', 'UNIONBANK.NS', 'CENTRALBK.NS', 'IOB.NS', 'BANKMAHA.NS', 'CANBK.NS', 'IDFCFIRSTB.NS', 'PNB.NS'],
    "Consumer Durables & Retail": ['TITAN.NS', 'HAVELLS.NS', 'VOLTAS.NS', 'BLUESTARCO.NS', 'WHIRLPOOL.NS', 'CROMPTON.NS', 'DIXON.NS', 'ZOMATO.NS', 'PAGEIND.NS', 'BATAINDIA.NS', 'RELAXO.NS', 'METROBRAND.NS', 'ABFRL.NS', 'TRENT.NS', 'VBL.NS', 'DMART.NS'],
    
    SECTOR_MAP = {
    "Nifty 50 Core": [
        'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'BHARTIARTL.NS', 'ICICIBANK.NS',
        'INFY.NS', 'SBIN.NS', 'ITC.NS', 'AXISBANK.NS', 'LT.NS',
        'HCLTECH.NS', 'MARUTI.NS', 'ULTRACEMCO.NS', 'SUNPHARMA.NS', 'JSWSTEEL.NS',
        'NTPC.NS', 'ADANIENT.NS', 'ADANIPORTS.NS', 'APOLLOHOSP.NS', 'ASIANPAINT.NS',
        'BAJAJ-AUTO.NS', 'BAJFINANCE.NS', 'BAJAJFINSV.NS', 'BEL.NS', 'BSE.NS',
        'CIPLA.NS', 'COALINDIA.NS', 'DRREDDY.NS', 'EICHERMOT.NS', 'ETERNAL.NS',
        'GRASIM.NS', 'HDFCLIFE.NS', 'HINDALCO.NS', 'HINDUNILVR.NS', 'INDIGO.NS',
        'JIOFIN.NS', 'KOTAKBANK.NS', 'M&M.NS', 'MAXHEALTH.NS', 'NESTLEIND.NS',
        'ONGC.NS', 'POWERGRID.NS', 'SBILIFE.NS', 'SHRIRAMFIN.NS', 'TATACONSUM.NS',
        'TATASTEEL.NS', 'TECHM.NS', 'TITAN.NS', 'TMPV.NS', 'TRENT.NS'
    ],  # <-- यहाँ कॉमा ज़रूरी है अगर इसके नीचे और सेक्टर्स हैं
    "IT": [
        'TCS.NS', 'INFY.NS'
    ]
}  # <-- सबसे अंत में यह ब्रैकेट होना ज़रूरी है




TOP_GRID_SECTORS = [
    ("IT", "IT (Information Technology)"),
    ("Auto", "Auto & Ancillaries"),
    ("Metal", "Metal & Mining"),
    ("Pharma", "Healthcare & Pharma"),
    ("Realty", "Realty (Real Estate)"),
    ("Defence", "Defence & Aerospace"),
    ("Tourism", "Tourism, Hotels & Aviation"),
    ("Chemicals", "Chemicals & Fertilizers"),
    ("Energy", "Oil & Gas / Energy"),
    ("Cap Markets", "Capital Markets & Exchanges"),
    ("BFSI", "Finance & Banking (BFSI)"),
    ("Consumer", "Consumer Durables & Retail")
]

selected_sector = st.sidebar.selectbox("🏛️ Select Market Sector:", list(SECTOR_MAP.keys()))

max_end_date = datetime.today()
default_start = max_end_date - timedelta(days=365)

st.sidebar.subheader("📅 Select Custom Date Range")
start_filter = st.sidebar.date_input("Start Date", default_start)
end_filter = st.sidebar.date_input("End Date", max_end_date)

def calculate_ema(series, length):
    return series.ewm(span=length, adjust=False).mean()

@st.cache_data(ttl=600)
def get_all_sectors_breadth():
    all_unique_tickers = list(set(t for tickers in SECTOR_MAP.values() for t in tickers))
    
    raw_data = yf.download(all_unique_tickers, period="2y", auto_adjust=True, progress=False, threads=True)
    close_df = raw_data['Close'] if isinstance(raw_data.columns, pd.MultiIndex) else raw_data
    close_df = close_df.sort_index()
    close_df.dropna(how='all', inplace=True)
    
    above_10, above_20, above_50, above_200, valid_mask = {}, {}, {}, {}, {}
    
    for ticker in close_df.columns:
        series = close_df[ticker].ffill()
        if len(series.dropna()) >= 200:
            ema10 = calculate_ema(series, 10)
            ema20 = calculate_ema(series, 20)
            ema50 = calculate_ema(series, 50)
            ema200 = calculate_ema(series, 200)
            
            is_valid = series.notna() & ema200.notna()
            valid_mask[ticker] = is_valid.astype(int)
            above_10[ticker] = ((series > ema10) & is_valid).astype(int)
            above_20[ticker] = ((series > ema20) & is_valid).astype(int)
            above_50[ticker] = ((series > ema50) & is_valid).astype(int)
            above_200[ticker] = ((series > ema200) & is_valid).astype(int)

    df_valid = pd.DataFrame(valid_mask, index=close_df.index)
    df_a10 = pd.DataFrame(above_10, index=close_df.index)
    df_a20 = pd.DataFrame(above_20, index=close_df.index)
    df_a50 = pd.DataFrame(above_50, index=close_df.index)
    df_a200 = pd.DataFrame(above_200, index=close_df.index)
    
    sector_results = {}
    for sector_name, tickers in SECTOR_MAP.items():
        avail_tickers = [t for t in tickers if t in df_valid.columns]
        if not avail_tickers:
            sector_results[sector_name] = pd.DataFrame()
            continue
            
        total_active = df_valid[avail_tickers].sum(axis=1)
        grouped = pd.DataFrame({
            'Date': df_valid.index.strftime('%Y-%m-%d'),
            'Total_Active': total_active.values,
            'A10': df_a10[avail_tickers].sum(axis=1).values,
            'A20': df_a20[avail_tickers].sum(axis=1).values,
            'A50': df_a50[avail_tickers].sum(axis=1).values,
            'A200': df_a200[avail_tickers].sum(axis=1).values
        })
        
        grouped = grouped[grouped['Total_Active'] >= 2].copy()
        
        grouped['10 EMA'] = round((grouped['A10'] / grouped['Total_Active']) * 100, 2)
        grouped['20 EMA'] = round((grouped['A20'] / grouped['Total_Active']) * 100, 2)
        grouped['50 EMA'] = round((grouped['A50'] / grouped['Total_Active']) * 100, 2)
        grouped['200 EMA'] = round((grouped['A200'] / grouped['Total_Active']) * 100, 2)
        
        grouped['10_SMA_for_10_EMA'] = round(grouped['10 EMA'].rolling(window=10).mean(), 2)
        grouped['10_SMA_for_20_EMA'] = round(grouped['20 EMA'].rolling(window=10).mean(), 2)
        grouped['10_SMA_for_50_EMA'] = round(grouped['50 EMA'].rolling(window=10).mean(), 2)
        grouped['10_SMA_for_200_EMA'] = round(grouped['200 EMA'].rolling(window=10).mean(), 2)
        
        sector_results[sector_name] = grouped
        
    return sector_results

with st.spinner("Scanning all NSE sectors for 50 EMA momentum..."):
    all_sector_data = get_all_sectors_breadth()
def create_mini_50ema_chart(df, short_name):
    fig = go.Figure()
    if df.empty:
        fig.update_layout(title=f"<b>{short_name}</b> (N/A)", height=95, margin=dict(l=2, r=2, t=22, b=2))
        return fig
        
    latest_val = df['50 EMA'].iloc[-1]
    line_color = "#00C853" if latest_val >= 50 else "#FF3D00"
    fill_color = "rgba(0, 200, 83, 0.12)" if latest_val >= 50 else "rgba(255, 61, 0, 0.12)"

    fig.add_trace(go.Scatter(
        x=df['Date'], y=df['50 EMA'], mode='lines',
        line=dict(color=line_color, width=2), fill='tozeroy', fillcolor=fill_color,
        hovertemplate=f"<b>{short_name} 50 EMA:</b> %{{y}}%<extra></extra>"
    ))
    fig.add_trace(go.Scatter(
        x=[df['Date'].iloc[-1]], y=[latest_val], mode='markers',
        marker=dict(color=line_color, size=5),
        hoverinfo='skip'
    ))

    fig.add_trace(go.Scatter(
        x=df['Date'], y=df['10_SMA_for_50_EMA'], mode='lines',
        line=dict(color='#2c3e50', width=1, dash='dot'),
        hovertemplate="<b>10 SMA:</b> %{y}%<extra></extra>"
    ))
    fig.add_hline(y=50, line_dash="dot", line_color="gray", line_width=0.8)
    fig.update_layout(
        title=dict(text=f"<b>{short_name}</b> ({latest_val:.0f}%)", font=dict(size=11), x=0.04, y=0.92),
         height=95, margin=dict(l=4, r=20, t=22, b=4),
        xaxis=dict(visible=False), yaxis=dict(visible=False, range=[0, 100]),
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False, hovermode="x unified"
    )
    return fig

row1_cols = st.columns(6)
for idx, col in enumerate(row1_cols):
    short_name, full_name = TOP_GRID_SECTORS[idx]
    df_mini = all_sector_data.get(full_name, pd.DataFrame()).tail(126)
    with col:
        with st.container(border=True):
            st.plotly_chart(create_mini_50ema_chart(df_mini, short_name), use_container_width=True, config={'displayModeBar': False})

row2_cols = st.columns(6)
for idx, col in enumerate(row2_cols):
    short_name, full_name = TOP_GRID_SECTORS[idx + 6]
    df_mini = all_sector_data.get(full_name, pd.DataFrame()).tail(126)
    with col:
        with st.container(border=True):
            st.plotly_chart(create_mini_50ema_chart(df_mini, short_name), use_container_width=True, config={'displayModeBar': False})

st.markdown("---")
df_breadth_raw = all_sector_data.get(selected_sector, pd.DataFrame()).copy()

def create_individual_plot(df, column_name, sma_column_name, color):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df[column_name], mode='lines', name=column_name, line=dict(color=color, width=2.5), hovertemplate="<b>Breadth:</b> %{y}%<extra></extra>"))
    fig.add_trace(go.Scatter(x=df['Date'], y=df[sma_column_name], mode='lines', name="10 SMA Line", line=dict(color='#2c3e50', width=1.5, dash='dot'), hovertemplate="<b>10 SMA:</b> %{y}%<extra></extra>"))
    fig.update_layout(
        title=f"<b>{column_name} Breadth + 10 SMA</b>", xaxis_title="Date", yaxis_title="% Stocks",
        template="plotly_white", height=310, hovermode="x unified",
        hoverlabel=dict(bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,0,0,0)", font=dict(color="#2c3e50", size=12)),
        spikedistance=-1, xaxis=dict(showspikes=True, spikethickness=1, spikedash="dash", spikemode="across")
    )
    return fig

df_breadth_raw['Date_Parsed'] = pd.to_datetime(df_breadth_raw['Date'])
mask = (df_breadth_raw['Date_Parsed'].dt.date >= start_filter) & (df_breadth_raw['Date_Parsed'].dt.date <= end_filter)
df_breadth = df_breadth_raw.loc[mask].copy()

st.markdown(f"### 📊 Sector Breadth Matrix: {selected_sector} Sector Scan")
st.plotly_chart(create_individual_plot(df_breadth, '10 EMA', '10_SMA_for_10_EMA', '#e74c3c'), use_container_width=True)
st.plotly_chart(create_individual_plot(df_breadth, '20 EMA', '10_SMA_for_20_EMA', '#e67e22'), use_container_width=True)
st.plotly_chart(create_individual_plot(df_breadth, '50 EMA', '10_SMA_for_50_EMA', '#f1c40f'), use_container_width=True)
st.plotly_chart(create_individual_plot(df_breadth, '200 EMA', '10_SMA_for_200_EMA', '#2ecc71'), use_container_width=True)

st.markdown("---")
latest_row = df_breadth.iloc[-1]
st.markdown(f"#### 🎯 Current {selected_sector} Breadth Status (As of Last Trade Date: {latest_row['Date']})")

m_col1, m_col2, m_col3, m_col4 = st.columns(4)
m_col1.metric("Above 10 EMA", f"{latest_row['10 EMA']}%")
m_col2.metric("Above 20 EMA", f"{latest_row['20 EMA']}%")
m_col3.metric("Above 50 EMA", f"{latest_row['50 EMA']}%")
m_col4.metric("Above 200 EMA", f"{latest_row['200 EMA']}%")

st.markdown("#### ⚡ Sector Momentum Signal")
breadth_50 = latest_row['50 EMA']
if breadth_50 >= 80:
    st.error(f"🔴 Extreme Overbought Zone ({breadth_50}%) - Sector peak levels par hai, new setups me stoploss tightly trail karein.")
elif breadth_50 >= 60:
    st.success(f"🟢 Strong Bullish Momentum ({breadth_50}%) - Trend dynamic mode me hai, momentum breakout setup follow karein.")
elif breadth_50 <= 20:
    st.info(f"🔵 Extreme Oversold Zone ({breadth_50}%) - High margin of safety area, quality value stocks long accumulate karein.")
else:
    st.warning(f"🟡 Neutral Consolidated Market ({breadth_50}%) - Range bound structure inside sector, trace alpha stocks.")

st.markdown("---")
st.markdown("### 📋 Filtered Historical Data Table")
final_table = df_breadth[['Date', '10 EMA', '20 EMA', '50 EMA', '200 EMA']].iloc[::-1]
csv_data = final_table.to_csv(index=False).encode('utf-8')
st.download_button(label="📥 Download Sector Excel Data (CSV)", data=csv_data, file_name=f"NSE_{selected_sector}_Breadth.csv", mime="text/csv")
st.dataframe(final_table, use_container_width=True)

