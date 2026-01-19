#!/usr/bin/env Python
# -*- coding: utf-8 -*-




#region 1. librairies

import matplotlib.pyplot as plt
import numpy as np
from random import random,seed
import pandas as pd
import os
from plotnine import *
from plotnine.data import mtcars
from plotnine import ggplot,theme_bw, geom_line, geom_smooth, geom_errorbar, geom_tile, aes,labs, stat_smooth, facet_wrap, theme_classic, geom_bar, geom_histogram, geom_jitter, geom_violin
from functools import reduce
from scipy import stats as stats
from math import *
from sklearn import linear_model
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
from scipy.ndimage import sobel
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LassoCV, Lasso
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.model_selection import cross_val_score 


#endregion
#########################################################################################################


#region 2. path



# new rootdir
rootdir='../../../../../../../'
homedir=rootdir + 'home/'

# path to new folder
poetry_nrl_analysis_path=homedir + 'path/to/folder/Python/Poetry_analysis/nrl_analysis/'

### urban
analysis_urban = poetry_nrl_analysis_path + 'results/urban'

### farmlands
circle_path=poetry_nrl_path + 'export/farmland_1/raster/luigi_swf/'

circles_shp_path = poetry_nrl_path + 'export/farmland_1/raster/luigi_swf/circles_distincs.shp'

analysis_farmlands = poetry_nrl_analysis_path + 'results/farmland/'


### rivers
# new analysis folder where csv are copied in 
analysis_rivers = poetry_nrl_analysis_path + 'results/rivers/'

## All
overall_analysis=poetry_nrl_analysis_path + 'results/all/'



#endregion
#########################################################################################################


#region 3. data

### urban

results_csv_path = analysis_urban + '/results_baseline2020_ucm_all.csv'
results_baseline2020_tot=pd.read_csv(results_csv_path)
results_baseline2020_tot['tmp_v_baseline']=results_baseline2020_tot['avg_tmp_v']-273.15
results_baseline2020_tot['City']=results_baseline2020_tot['OBJECTID']

results_csv_path = analysis_urban + '/results_bau2050_ucm_all.csv'
results_baseline2050_tot=pd.read_csv(results_csv_path)
results_baseline2050_tot['tmp_v_bau']=results_baseline2050_tot['avg_tmp_v']-273.15
results_baseline2050_tot['City']=results_baseline2050_tot['OBJECTID']

results_csv_path = analysis_urban + '/results_nrl2050_ucm_all.csv'
results_nrl2050_tot=pd.read_csv(results_csv_path)
results_nrl2050_tot['tmp_v_nrl']=results_nrl2050_tot['avg_tmp_v']-273.15
results_nrl2050_tot['City']=results_nrl2050_tot['OBJECTID']

results_csv_path = analysis_urban + '/results_max2050_ucm_all.csv'
results_max2050_tot=pd.read_csv(results_csv_path)
results_max2050_tot['tmp_v_max']=results_max2050_tot['avg_tmp_v']-273.15
results_max2050_tot['City']=results_max2050_tot['OBJECTID']


results_csv_path = analysis_urban + '/data_results_compar_scenario_ucm_all.csv'
results_compar_all=pd.read_csv(results_csv_path)


cost_csv_path = analysis_urban + '/data_results_ucm_cost_implementation.csv'
costs=pd.read_csv(cost_csv_path)



data_modif_urban=costs

data_modif_urban = pd.merge(data_modif_urban, results_baseline2020_tot[['City', 'tmp_v_baseline']], on='City', how='left')
data_modif_urban = pd.merge(data_modif_urban, results_baseline2050_tot[['City', 'tmp_v_bau']], on='City', how='left')
data_modif_urban = pd.merge(data_modif_urban, results_nrl2050_tot[['City', 'tmp_v_nrl']], on='City', how='left')
data_modif_urban = pd.merge(data_modif_urban, results_max2050_tot[['City', 'tmp_v_max']], on='City', how='left')

data_modif_urban.columns

### Farmland




B_sum_results_path=analysis_farmlands + 'invest_swy_B_sum_results_farmland.csv'
B_sum_results=pd.read_csv(B_sum_results_path, index_col=0)
L_sum_results_path=analysis_farmlands + 'invest_swy_L_sum_results_farmland.csv'
L_sum_results=pd.read_csv(L_sum_results_path, index_col=0)
L_avail_sum_results_path=analysis_farmlands + 'invest_swy_L_avail_sum_results_farmland.csv'
L_avail_sum_results=pd.read_csv(L_avail_sum_results_path, index_col=0)
QF_results_path=analysis_farmlands + 'invest_swy_QF_results_farmland.csv'
QF_results=pd.read_csv(QF_results_path, index_col=0)
Vri_results_path=analysis_farmlands + 'invest_swy_Vri_results_farmland.csv'
Vri_results=pd.read_csv(Vri_results_path, index_col=0)

Area_circle_path=analysis_farmlands + 'Area_circle_m2.csv'
Area_circle=pd.read_csv(Area_circle_path, index_col=0)

qb_results_shp_path=analysis_farmlands + 'invest_swy_results_shp_qb_farmland.csv'
qb_results_shp=pd.read_csv(qb_results_shp_path, index_col=0)
vri_results_shp_path=analysis_farmlands + 'invest_swy_results_shp_vri_farmland.csv'
vri_results_shp=pd.read_csv(vri_results_shp_path, index_col=0)

B_sum_results_rc_path=analysis_farmlands + 'invest_swy_B_sum_results_rc_farmland.csv'
B_sum_results_rc=pd.read_csv(B_sum_results_rc_path, index_col=0)
L_sum_results_rc_path=analysis_farmlands + 'invest_swy_L_sum_results_rc_farmland.csv'
L_sum_results_rc=pd.read_csv(L_sum_results_rc_path, index_col=0)
L_avail_sum_results_rc_path=analysis_farmlands + 'invest_swy_L_avail_sum_results_rc_farmland.csv'
L_avail_sum_results_rc=pd.read_csv(L_avail_sum_results_rc_path, index_col=0)
QF_results_rc_path=analysis_farmlands + 'invest_swy_QF_results_rc_farmland.csv'
QF_results_rc=pd.read_csv(QF_results_rc_path, index_col=0)
Vri_results_rc_path=analysis_farmlands + 'invest_swy_Vri_results_rc_farmland.csv'
Vri_results_rc=pd.read_csv(Vri_results_rc_path, index_col=0)
Qb_shp_results_rc_path=analysis_farmlands + 'invest_swy_Qb_shp_results_rc_farmland.csv'
Qb_shp_results_rc=pd.read_csv(Qb_shp_results_rc_path, index_col=0)
Vri_shp_results_rc_path=analysis_farmlands + 'invest_swy_Vri_shp_results_rc_farmland.csv'
Vri_shp_results_rc=pd.read_csv(Vri_shp_results_rc_path, index_col=0)

prop_lulc_path=poetry_nrl_path + 'results/farmland/results_v3/proportion_lulc_in_circles.csv'
prop_lulc=pd.read_csv(prop_lulc_path, index_col=0)

Costs_path=analysis_farmlands + 'data_costs_farmlands.csv'
Costs=pd.read_csv(Costs_path, index_col=0)

Data_clim_path=analysis_farmlands + 'data_costs_clim_lulc_mca_farmlands.csv'
Data_clim=pd.read_csv(Data_clim_path, index_col=0)

# merge data with costs

B_sum_results=pd.merge(B_sum_results, Costs[['id', 'costs_nrl_min', 'costs_nrl_max',
                                             'costs_nrl_mean', 'costs_max_min', 'costs_max_max', 'costs_max_mean',
                                             'costs_diff_min', 'costs_diff_max', 'costs_diff_mean']],  on='id', how='left')

B_sum_results.columns


### Rivers


Q_results_path=analysis_rivers + 'invest_ufm_Q_results_rivers.csv'
Q_results=pd.read_csv(Q_results_path, index_col=0)
Ri_results_path=analysis_rivers + 'invest_ufm_Ri_results_rivers.csv'
Ri_results=pd.read_csv(Ri_results_path, index_col=0)
R_m3_results_path=analysis_rivers + 'invest_ufm_R_m3_results_rivers.csv'
R_m3_results=pd.read_csv(R_m3_results_path, index_col=0)
Ri_shp_results_path=analysis_rivers + 'invest_ufm_Ri_shp_results_rivers.csv'
Ri_shp_results=pd.read_csv(Ri_shp_results_path, index_col=0)
R_m3_shp_results_path=analysis_rivers + 'invest_ufm_R_m3_shp_results_rivers.csv'
R_m3_shp_results=pd.read_csv(R_m3_shp_results_path, index_col=0)
Q_shp_results_path=analysis_rivers + 'invest_ufm_Q_shp_results_rivers.csv'
Q_shp_results=pd.read_csv(Q_shp_results_path, index_col=0)

Area_circle_path=analysis_rivers + 'Area_circle_m2.csv'
Area_circle=pd.read_csv(Area_circle_path, index_col=0)


prop_lulc_path=poetry_nrl_path + 'export/rivers_1/prop_lulc_in_top_risk_rivers.csv'
prop_lulc=pd.read_csv(prop_lulc_path, index_col=0)


Costs_path=poetry_nrl_path + 'export/rivers_1/Costs_rivers_nrl_max.csv'
Costs=pd.read_csv(Costs_path, index_col= 0)

data_cba_path=poetry_nrl_path + '/export/rivers_1/data_cba_rivers.csv'
data_cba=pd.read_csv(data_cba_path, index_col= 0)


# merge data with costs

Q_shp_results=pd.merge(Q_shp_results, Costs[['id', 'nrl_min', 'nrl_max', 'nrl_mean', 'max_min', 'max_max',
                                        'max_mean', 'nrl_min_ha', 'nrl_mean_ha', 'nrl_max_ha', 'max_min_ha',
                                        'max_mean_ha', 'max_max_ha', 'diff_min', 'diff_mean', 'diff_max']],  on='id', how='left')

Q_shp_results.columns



#endregion
#########################################################################################################



#region 4. Urban

### Urban

# compute relative change (increase) of Tmp v from Baseline : complicated because lower difference = great ES gain
data_modif_urban['Tmp_baseline_std']=(data_modif_urban['tmp_v_baseline']-np.nanmean(data_modif_urban['tmp_v_baseline']))/np.nanstd(data_modif_urban['tmp_v_baseline'])
data_modif_urban['Tmp_diff_baseline_bau']= data_modif_urban['Tmp_baseline_std'] - 100*(data_modif_urban['tmp_v_bau']- data_modif_urban['tmp_v_baseline']) / data_modif_urban['tmp_v_baseline']
data_modif_urban['Tmp_diff_baseline_nrl']= data_modif_urban['Tmp_baseline_std'] - 100*(data_modif_urban['tmp_v_nrl']- data_modif_urban['tmp_v_baseline']) / data_modif_urban['tmp_v_baseline']
data_modif_urban['Tmp_diff_baseline_max']= data_modif_urban['Tmp_baseline_std'] - 100*(data_modif_urban['tmp_v_max']- data_modif_urban['tmp_v_baseline']) / data_modif_urban['tmp_v_baseline']


# need to reoreder manually to plot in right order
data_modif_urban['a_Tmp_baseline_std']=data_modif_urban['Tmp_baseline_std'].copy()
data_modif_urban['b_Tmp_diff_baseline_bau']=data_modif_urban['Tmp_diff_baseline_bau'].copy()
data_modif_urban['c_Tmp_diff_baseline_nrl']=data_modif_urban['Tmp_diff_baseline_nrl'].copy()
data_modif_urban['d_Tmp_diff_baseline_max']=data_modif_urban['Tmp_diff_baseline_max'].copy()



data_modif_urban_melt = pd.melt(data_modif_urban[["a_Tmp_baseline_std","b_Tmp_diff_baseline_bau","c_Tmp_diff_baseline_nrl", "d_Tmp_diff_baseline_max"]], var_name='Scenario', value_name='Value')


data_modif_urban_melt['Position'] = data_modif_urban_melt['Scenario'].map({
    'a_Tmp_baseline_std': 1,
    'b_Tmp_diff_baseline_bau': 2,
    'c_Tmp_diff_baseline_nrl': 2,
    'd_Tmp_diff_baseline_max': 2
})


p = (ggplot(data_modif_urban_melt)
     + geom_boxplot(aes(x='factor(Position)', y='Value', color='Scenario'), position=position_dodge(width=0.75))
     + scale_x_discrete(labels=['2020', '2050'])
     + scale_color_manual(values=["#000000FF", "#0E6EB3", '#ff7f0e', '#2ca02c'], 
                         breaks=['a_Tmp_baseline_std', 'b_Tmp_diff_baseline_bau', 'c_Tmp_diff_baseline_nrl', 'd_Tmp_diff_baseline_max' ],
                         labels=['Baseline', 'BAU', 'NRL', 'MAX']) 
     + labs(x='Time', y='Ecosystem service change (%)') 
     + theme_bw()
     + theme(axis_text_x=element_text(size=10)))
p.show()
# # # p.save(filename=overall_analysis + "boxplot_urban_values_all_scenarios_v2.svg", width=6, height=6, dpi=600)

# with points and errorbars

median_urban_point=pd.DataFrame({"Baseline":[data_modif_urban['a_Tmp_baseline_std'].median()],
                           "BAU":[data_modif_urban['b_Tmp_diff_baseline_bau'].median()],
                           "NRL":[data_modif_urban['c_Tmp_diff_baseline_nrl'].median()],
                           "MAX":[data_modif_urban['d_Tmp_diff_baseline_max'].median()]})

median_urban_point_df=pd.DataFrame({"Value": median_urban_point.squeeze()})
median_urban_point_df['Scenario']=median_urban_point_df.index

median_urban_point_df['Position'] = median_urban_point_df['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.9,
    'NRL': 2,
    'MAX': 2.1
})



std_urban_point=pd.DataFrame({"Baseline":[data_modif_urban['a_Tmp_baseline_std'].std()],
                           "BAU":[data_modif_urban['b_Tmp_diff_baseline_bau'].std()],
                           "NRL":[data_modif_urban['c_Tmp_diff_baseline_nrl'].std()],
                           "MAX":[data_modif_urban['d_Tmp_diff_baseline_max'].std()]})

errorbar_urban_df=pd.DataFrame({"min":median_urban_point_df['Value']-std_urban_point.squeeze(),
                       "max":median_urban_point_df['Value']+std_urban_point.squeeze()})

errorbar_urban_df['Scenario']=errorbar_urban_df.index

errorbar_urban_df['Position'] = errorbar_urban_df['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.9,
    'NRL': 2,
    'MAX': 2.1
})



p = (ggplot(median_urban_point_df)
     + geom_point(aes(x='(Position)', y='Value', color='Scenario'))
    #  + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)', color='Scenario'), width=0.01, size=0.2, data=errorbar_urban_df)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='Black', width=0.01, size=0.2, data=errorbar_urban_df)
     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))
p.show()
# # # p.save(filename=overall_analysis + "boxplot_urban_values_all_scenarios_points_bars_v2.svg", width=6, height=6, dpi=600)




#endregion
##################################################################################

#region farmlands

B_sum_results.columns
# compute relative change (increase) of Tmp v from Baseline
B_sum_results['B_sum_baseline_std']= (B_sum_results['baseline']-np.nanmean(B_sum_results['baseline']))/np.nanstd(B_sum_results['baseline'])
B_sum_results['B_sum_baseline_bau']=B_sum_results['B_sum_baseline_std'] + 100*(B_sum_results['bau']- B_sum_results['baseline']) / B_sum_results['baseline']
B_sum_results['B_sum_baseline_nrl']=B_sum_results['B_sum_baseline_std'] + 100*(B_sum_results['nrl']- B_sum_results['baseline']) / B_sum_results['baseline']
B_sum_results['B_sum_baseline_max']=B_sum_results['B_sum_baseline_std'] + 100*(B_sum_results['max']- B_sum_results['baseline']) / B_sum_results['baseline']

# need to reoreder manually to plot in right order
B_sum_results['a_B_sum_baseline_std']=B_sum_results['B_sum_baseline_std'].copy()
B_sum_results['b_B_sum_baseline_bau']=B_sum_results['B_sum_baseline_bau'].copy()
B_sum_results['c_B_sum_baseline_nrl']=B_sum_results['B_sum_baseline_nrl'].copy()
B_sum_results['d_B_sum_baseline_max']=B_sum_results['B_sum_baseline_max'].copy()


B_sum_results_melt = pd.melt(B_sum_results[["a_B_sum_baseline_std","b_B_sum_baseline_bau","c_B_sum_baseline_nrl", "d_B_sum_baseline_max"]], var_name='Scenario', value_name='Value')


B_sum_results_melt['Position'] = B_sum_results_melt['Scenario'].map({
    'a_B_sum_baseline_std': 1,
    'b_B_sum_baseline_bau': 2,
    'c_B_sum_baseline_nrl': 2,
    'd_B_sum_baseline_max': 2
})

B_sum_results_melt.describe() #1412
B_sum_results_melt_na=B_sum_results_melt.dropna() #899

# drop the na


p = (ggplot(B_sum_results_melt_na)
     + geom_boxplot(aes(x='factor(Position)', y='Value', color='Scenario'), position=position_dodge(width=0.75))
     + scale_x_discrete(labels=['2020', '2050'])
     + scale_color_manual(values=["#000000FF", "#0E6EB3", '#ff7f0e', '#2ca02c'], 
                         breaks=['a_B_sum_baseline_std', 'b_B_sum_baseline_bau', 'c_B_sum_baseline_nrl', 'd_B_sum_baseline_max' ],
                         labels=['Baseline', 'BAU', 'NRL', 'MAX']) 
     + labs(x='Time', y='Ecosystem service change (%)') 
     + ylim(0, 500)
     + theme_bw()
     + theme(axis_text_x=element_text(size=10)))
p.show()
# # # # p.save(filename=overall_analysis + "boxplot_farmalnd_values_all_scenarios.svg", width=6, height=6, dpi=600)

# with points and errorbars

median_farmland_point=pd.DataFrame({"Baseline":[B_sum_results['a_B_sum_baseline_std'].median()],
                           "BAU":[B_sum_results['b_B_sum_baseline_bau'].median()],
                           "NRL":[B_sum_results['c_B_sum_baseline_nrl'].median()],
                           "MAX":[B_sum_results['d_B_sum_baseline_max'].median()]})

median_farmland_point_df=pd.DataFrame({"Value": median_farmland_point.squeeze()})
median_farmland_point_df['Scenario']=median_farmland_point_df.index

median_farmland_point_df['Position'] = median_farmland_point_df['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.9,
    'NRL': 2,
    'MAX': 2.1
})



std_farmland_point=pd.DataFrame({"Baseline":[B_sum_results['a_B_sum_baseline_std'].std()],
                           "BAU":[B_sum_results['b_B_sum_baseline_bau'].std()],
                           "NRL":[B_sum_results['c_B_sum_baseline_nrl'].std()],
                           "MAX":[B_sum_results['d_B_sum_baseline_max'].std()]})

errorbar_farmland_df=pd.DataFrame({"min":median_farmland_point_df['Value']-std_farmland_point.squeeze(),
                       "max":median_farmland_point_df['Value']+std_farmland_point.squeeze()})

errorbar_farmland_df['Scenario']=errorbar_farmland_df.index

errorbar_farmland_df['Position'] = errorbar_farmland_df['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.9,
    'NRL': 2,
    'MAX': 2.1
})



p = (ggplot(median_farmland_point_df)
     + geom_point(aes(x='(Position)', y='Value', color='Scenario'))
    #  + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)', color='Scenario'), width=0.01, size=0.2, data=errorbar_farmland_df)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='Black', width=0.01, size=0.2, data=errorbar_farmland_df)
     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))
p.show()
# # # p.save(filename=overall_analysis + "boxplot_farmland_values_all_scenarios_points_bars.svg", width=6, height=6, dpi=600)


#endregion
##################################################################################

#region rivers


Q_shp_results.columns
# compute relative change (increase) of Tmp v from Baseline
Q_shp_results['Q_shp_baseline_std']= (Q_shp_results['baseline']-np.nanmean(Q_shp_results['baseline']))/np.nanstd(Q_shp_results['baseline'])
Q_shp_results['Q_shp_baseline_bau']=Q_shp_results['Q_shp_baseline_std'] - 100*(Q_shp_results['bau']- Q_shp_results['baseline']) / Q_shp_results['baseline']
Q_shp_results['Q_shp_baseline_nrl']=Q_shp_results['Q_shp_baseline_std'] - 100*(Q_shp_results['nrl']- Q_shp_results['baseline']) / Q_shp_results['baseline']
Q_shp_results['Q_shp_baseline_max']=Q_shp_results['Q_shp_baseline_std'] - 100*(Q_shp_results['max']- Q_shp_results['baseline']) / Q_shp_results['baseline']

# need to reoreder manually to plot in right order
Q_shp_results['a_Q_shp_baseline_std']=Q_shp_results['Q_shp_baseline_std'].copy()
Q_shp_results['b_Q_shp_baseline_bau']=Q_shp_results['Q_shp_baseline_bau'].copy()
Q_shp_results['c_Q_shp_baseline_nrl']=Q_shp_results['Q_shp_baseline_nrl'].copy()
Q_shp_results['d_Q_shp_baseline_max']=Q_shp_results['Q_shp_baseline_max'].copy()


Q_shp_results_melt = pd.melt(Q_shp_results[["a_Q_shp_baseline_std","b_Q_shp_baseline_bau","c_Q_shp_baseline_nrl", "d_Q_shp_baseline_max"]], var_name='Scenario', value_name='Value')


Q_shp_results_melt['Position'] = Q_shp_results_melt['Scenario'].map({
    'a_Q_shp_baseline_std': 1,
    'b_Q_shp_baseline_bau': 2,
    'c_Q_shp_baseline_nrl': 2,
    'd_Q_shp_baseline_max': 2
})

Q_shp_results_melt.describe() #792
Q_shp_results_melt_na=Q_shp_results_melt.dropna() #786

# drop the na


p = (ggplot(Q_shp_results_melt_na)
     + geom_boxplot(aes(x='factor(Position)', y='Value', color='Scenario'), position=position_dodge(width=0.75))
     + scale_x_discrete(labels=['2020', '2050'])
     + scale_color_manual(values=["#000000FF", "#0E6EB3", '#ff7f0e', '#2ca02c'], 
                         breaks=['a_Q_shp_baseline_std', 'b_Q_shp_baseline_bau', 'c_Q_shp_baseline_nrl', 'd_Q_shp_baseline_max' ],
                         labels=['Baseline', 'BAU', 'NRL', 'MAX']) 
     + labs(x='Time', y='Ecosystem service change (%)') 
    #  + ylim(0, 500)
     + theme_bw()
     + theme(axis_text_x=element_text(size=10)))
p.show()
# # # p.save(filename=overall_analysis + "boxplot_rivers_values_all_scenarios.svg", width=6, height=6, dpi=600)

# with points and errorbars

median_rivers_point=pd.DataFrame({"Baseline":[Q_shp_results['a_Q_shp_baseline_std'].median()],
                           "BAU":[Q_shp_results['b_Q_shp_baseline_bau'].median()],
                           "NRL":[Q_shp_results['c_Q_shp_baseline_nrl'].median()],
                           "MAX":[Q_shp_results['d_Q_shp_baseline_max'].median()]})

median_rivers_point_df=pd.DataFrame({"Value": median_rivers_point.squeeze()})
median_rivers_point_df['Scenario']=median_rivers_point_df.index

median_rivers_point_df['Position'] = median_rivers_point_df['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.9,
    'NRL': 2,
    'MAX': 2.1
})



std_rivers_point=pd.DataFrame({"Baseline":[Q_shp_results['a_Q_shp_baseline_std'].std()],
                           "BAU":[Q_shp_results['b_Q_shp_baseline_bau'].std()],
                           "NRL":[Q_shp_results['c_Q_shp_baseline_nrl'].std()],
                           "MAX":[Q_shp_results['d_Q_shp_baseline_max'].std()]})

errorbar_rivers_df=pd.DataFrame({"min":median_rivers_point_df['Value']-std_rivers_point.squeeze(),
                       "max":median_rivers_point_df['Value']+std_rivers_point.squeeze()})

errorbar_rivers_df['Scenario']=errorbar_rivers_df.index

errorbar_rivers_df['Position'] = errorbar_rivers_df['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.9,
    'NRL': 2,
    'MAX': 2.1
})



p = (ggplot(median_rivers_point_df)
     + geom_point(aes(x='(Position)', y='Value', color='Scenario'))
    #  + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)', color='Scenario'), width=0.01, size=0.2, data=errorbar_rivers_df)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='Black', width=0.01, size=0.2, data=errorbar_rivers_df)
     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))
p.show()
# # # p.save(filename=overall_analysis + "boxplot_rivers_values_all_scenarios_points_bars.svg", width=6, height=6, dpi=600)




#endregion
##################################################################################


#region All habitat 


# change order : by habitat

median_urban_point_df_all_bis=median_urban_point_df.copy()

median_urban_point_df_all_bis['Position'] = median_urban_point_df_all_bis['Scenario'].map({
    'Baseline': 0.95,
    'BAU': 1.65,
    'NRL': 1.70,
    'MAX': 1.75
})


errorbar_urban_df_all_bis=errorbar_urban_df.copy()

errorbar_urban_df_all_bis['Position'] = errorbar_urban_df_all_bis['Scenario'].map({
    'Baseline': 0.95,
    'BAU': 1.65,
    'NRL': 1.70,
    'MAX': 1.75
})

###

median_rivers_point_df_all_bis=median_rivers_point_df.copy()

median_rivers_point_df_all_bis['Position'] = median_rivers_point_df_all_bis['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.90,
    'NRL': 1.95,
    'MAX': 2.0
})


errorbar_rivers_df_all_bis=errorbar_rivers_df.copy()

errorbar_rivers_df_all_bis['Position'] = errorbar_rivers_df_all_bis['Scenario'].map({
    'Baseline': 1,
    'BAU': 1.90,
    'NRL': 1.95,
    'MAX': 2.0
})

#####


median_farmland_point_df_all_bis=median_farmland_point_df.copy()

median_farmland_point_df_all_bis['Position'] = median_farmland_point_df_all_bis['Scenario'].map({
    'Baseline': 1.05,
    'BAU': 2.15,
    'NRL': 2.2,
    'MAX': 2.25
})


errorbar_farmland_df_all_bis=errorbar_farmland_df.copy()

errorbar_farmland_df_all_bis['Position'] = errorbar_farmland_df_all_bis['Scenario'].map({
    'Baseline': 1.05,
    'BAU': 2.15,
    'NRL': 2.2,
    'MAX': 2.25
})






# with errorbar
p = (ggplot()
     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='d', data=median_urban_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_urban_df_all_bis)

     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='p', data=median_rivers_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_rivers_df_all_bis)

     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='s', data=median_farmland_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_farmland_df_all_bis)

     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))

p.show()

# # p.save(filename=overall_analysis + "boxplot_all_habitats_order2_values_all_scenarios_points_bars.svg", width=6, height=6, dpi=600)




#endregion
############################################################
#region with costs

#### Order 2
median_urban_point_df_all_bis.columns

cost_urban=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Cost':[1, 1, data_modif_urban['price_sdg_mean'].apply('median')/(10**8), data_modif_urban['price_nrl_mean'].apply('median')/(10**8)] })

median_urban_point_df_all_bis=pd.merge(median_urban_point_df_all_bis, cost_urban, on='Scenario', how='left')


cost_farmland=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Cost':[1, 1, B_sum_results['costs_nrl_mean'].apply('mean')/(10**8), B_sum_results['costs_max_mean'].apply('mean')/(10**8)] })

median_farmland_point_df_all_bis=pd.merge(median_farmland_point_df_all_bis, cost_farmland, on='Scenario', how='left')


cost_rivers=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Cost':[1, 1, Q_shp_results['nrl_mean'].apply('mean')/(10**8), Q_shp_results['max_mean'].apply('mean')/(10**8)] })

median_rivers_point_df_all_bis=pd.merge(median_rivers_point_df_all_bis, cost_rivers, on='Scenario', how='left')


p = (ggplot()
     + geom_point(aes(x='(Position)', y='Value', color='Scenario', size='Cost'), shape='d', data=median_urban_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_urban_df_all_bis2)

     + geom_point(aes(x='(Position)', y='Value', color='Scenario', size='Cost'), shape='p', data=median_rivers_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_rivers_df_all_bis2)

     + geom_point(aes(x='(Position)', y='Value', color='Scenario',size='Cost'), shape='s', data=median_farmland_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_farmland_df_all_bis2)

     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))

p.show()
# p.save(filename=overall_analysis + "boxplot_all_habitats_order2_values_all_scenarios_points_bars_std2_costs.svg", width=6, height=6, dpi=600)


## With cost as other circle


cost_urban=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Cost100':[1, 1, 100*data_modif_urban['price_sdg_mean'].apply('median')/(10**8), 100*data_modif_urban['price_nrl_mean'].apply('median')/(10**8)] })

median_urban_point_df_all_bis=pd.merge(median_urban_point_df_all_bis, cost_urban, on='Scenario', how='left')


cost_farmland=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Cost100':[1, 1, 100*B_sum_results['costs_nrl_mean'].apply('median')/(10**8), 100*B_sum_results['costs_max_mean'].apply('median')/(10**8)] })

median_farmland_point_df_all_bis=pd.merge(median_farmland_point_df_all_bis, cost_farmland, on='Scenario', how='left')


cost_rivers=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Cost100':[1, 1, 100*Q_shp_results['nrl_mean'].apply('median')/(10**8), 100*Q_shp_results['max_mean'].apply('median')/(10**8)] })
median_rivers_point_df_all_bis=pd.merge(median_rivers_point_df_all_bis, cost_rivers, on='Scenario', how='left')


###log

cost_urban=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Costlog':[1, 1, log10(data_modif_urban['price_sdg_mean'].apply('median')/(10**8)), log10(data_modif_urban['price_nrl_mean'].apply('median')/(10**8))] })

median_urban_point_df_all_bis=pd.merge(median_urban_point_df_all_bis, cost_urban, on='Scenario', how='left')


cost_farmland=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Costlog':[1, 1, log10(B_sum_results['costs_nrl_mean'].apply('median')/(10**8)), log10(B_sum_results['costs_max_mean'].apply('median')/(10**8))] })

median_farmland_point_df_all_bis=pd.merge(median_farmland_point_df_all_bis, cost_farmland, on='Scenario', how='left')


cost_rivers=pd.DataFrame({'Scenario':['BAU', 'Baseline', 'NRL', 'MAX'], 
                         'Costlog':[1, 1, log10(Q_shp_results['nrl_mean'].apply('median')/(10**8)), log10(Q_shp_results['max_mean'].apply('median')/(10**8))] })
median_rivers_point_df_all_bis=pd.merge(median_rivers_point_df_all_bis, cost_rivers, on='Scenario', how='left')




p = (ggplot()
     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='d', data=median_urban_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_urban_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Costlog'), color='black', alpha=0.1, shape='o', data=median_urban_point_df_all_bis)


     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='p', data=median_rivers_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_rivers_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Costlog'), color='black', alpha=0.1, shape='o', data=median_rivers_point_df_all_bis)


     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='s', data=median_farmland_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_farmland_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Costlog'), color='black', alpha=0.1, shape='o', data=median_farmland_point_df_all_bis)


     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))

p.show()
# p.save(filename=overall_analysis + "boxplot_all_habitats_order2_values_all_scenarios_points_bars_std2_costs_in_black_circles.svg", width=6, height=6, dpi=600)


### With only two costs values
median_urban_point_df_all_ter=median_urban_point_df_all_bis.iloc[2:4]

median_rivers_point_df_all_ter=median_rivers_point_df_all_bis.iloc[2:4]

median_farmland_point_df_all_ter=median_farmland_point_df_all_bis.iloc[2:4]



p = (ggplot()
     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='d', data=median_urban_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_urban_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Costlog'), color='black', alpha=0.1, shape='o', data=median_urban_point_df_all_ter)


     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='p', data=median_rivers_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_rivers_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Costlog'), color='black', alpha=0.1, shape='o', data=median_rivers_point_df_all_ter)


     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='s', data=median_farmland_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_farmland_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Costlog'), color='black', alpha=0.1, shape='o', data=median_farmland_point_df_all_ter)


     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))

p.show()
# p.save(filename=overall_analysis + "boxplot_all_habitats_order2_values_all_scenarios_points_bars_std2_costs_log_subset_in_black_circles.svg", width=6, height=6, dpi=600)


## with costs 100

p = (ggplot()
     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='d', data=median_urban_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_urban_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Cost100'), color='black', alpha=0.1, shape='o', data=median_urban_point_df_all_ter)
     + scale_size_continuous(range=(10, 20))

     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='p', data=median_rivers_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_rivers_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Cost100'), color='black', alpha=0.1, shape='o', data=median_rivers_point_df_all_ter)
     + scale_size_continuous(range=(10, 20))


     + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='s', data=median_farmland_point_df_all_bis)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_farmland_df_all_bis2)
     + geom_point(aes(x='(Position)', y='Value', size='Cost100'), color='black', alpha=0.1, shape='o', data=median_farmland_point_df_all_ter)
     + scale_size_continuous(range=(10, 20))

     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
     + theme_bw()
     + theme(axis_text_x=element_blank()))

p.show()
# p.save(filename=overall_analysis + "boxplot_all_habitats_order2_values_all_scenarios_points_bars_std2_costs_10e2_subset_in_black_circles.svg", width=6, height=6, dpi=600)




####
#   + geom_point(aes(x='(Position)', y='Value', color='Scenario', size='Cost100'), shape='s', data=median_farmland_point_df_all_bis, scale_size_range=(5, 15))

# scale_size_range=(5, 15) : Ajustez les valeurs pour définir la taille minimale et maximale des points. N'hésitez pas à modifier ces chiffres selon vos préférences.



def plotsize(rangemin, rangemax):
        
    p = (ggplot()
        + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='d', data=median_urban_point_df_all_bis)
        + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_urban_df_all_bis2)
        + geom_point(aes(x='(Position)', y='Value', size='Cost'), color='black', alpha=0.1, shape='o', data=median_urban_point_df_all_ter)

        + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='p', data=median_rivers_point_df_all_bis)
        + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_rivers_df_all_bis2)
        + geom_point(aes(x='(Position)', y='Value', size='Cost'), color='black', alpha=0.1, shape='o', data=median_rivers_point_df_all_ter)

        + geom_point(aes(x='(Position)', y='Value', color='Scenario'), shape='s', data=median_farmland_point_df_all_bis)
        + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color='black', width=0.01, size=0.2, data=errorbar_farmland_df_all_bis2)
        + geom_point(aes(x='(Position)', y='Value', size='Cost'), color='black', alpha=0.1, shape='o', data=median_farmland_point_df_all_ter)
        + scale_size_continuous(range=(rangemin, rangemax))

        + labs(x='Time', y='Ecosystem service change (%)', title=str(rangemin)+", "+str(rangemax))
        #  + scale_x_discrete(labels=['2020', ' a', '2050', 'b '])
        + geom_abline(intercept=0, slope=0, color="#464646FF")
        # + theme_bw()
        + theme_classic()
        + theme(axis_text_x=element_blank()))
    return p


rangemin=10
rangemax=15
p=plotsize(rangemin,rangemax)
p.show()

# p.save(filename=overall_analysis + "boxplot_all_habitats_order2_values_all_scenarios_points_bars_std2_costs_10e2_subset_in_black_circles_" + str(rangemin) + "_" + str(rangemax) + "_v3_theme_classic.svg", width=10, height=8, dpi=600)
p.save(filename=overall_analysis + "boxplot_all_habitats_order2_values_all_scenarios_points_bars_std2_costs_10e2_subset_in_black_circles_" + str(rangemin) + "_" + str(rangemax) + "_v3_theme_classic.svg", width=10, height=8, dpi=600)


for i in range(1,10):
    for j in range(2,50):
        if i<j:
            p=plotsize(i,j)
            # p.save(filename=overall_analysis + "size/boxplot_all_habitats_order2_values_all_scenarios_points_bars_std2_costs_10e2_subset_in_black_circles_" + str(i) + "_" + str(j) + ".svg", width=6, height=6, dpi=600)




##### WITH SUPERPOSED HABITATS 

median_baseline_point_df_all=pd.DataFrame({"habitat":["1urban", "2farmlands", "3rivers", "1urban", "2farmlands", "3rivers", "1urban", "2farmlands", "3rivers", "1urban", "2farmlands", "3rivers"],
                                           "scenario":["1baseline", "1baseline", "1baseline", "2bau", "2bau", "2bau", "3nrl", "3nrl", "3nrl", "4max", "4max", "4max"],
                                           "value":[median_urban_point_df_all_bis['Value'].iloc[0], median_farmland_point_df_all_bis['Value'].iloc[0], median_rivers_point_df_all_bis['Value'].iloc[0],
                                                    median_urban_point_df_all_bis['Value'].iloc[1], median_farmland_point_df_all_bis['Value'].iloc[1], median_rivers_point_df_all_bis['Value'].iloc[1],
                                                    median_urban_point_df_all_bis['Value'].iloc[2], median_farmland_point_df_all_bis['Value'].iloc[2], median_rivers_point_df_all_bis['Value'].iloc[2],
                                                    median_urban_point_df_all_bis['Value'].iloc[3], median_farmland_point_df_all_bis['Value'].iloc[3], median_rivers_point_df_all_bis['Value'].iloc[3]
                                                    ]})




median_baseline_point_df_all['Position'] = median_baseline_point_df_all['scenario'].map({
    '1baseline': 1,
    '2bau': 2.1,
    '3nrl': 2.5,
    '4max': 2.9
})

errorbar_urban_df_all_bis2['Position']=[1, 2.1, 2.5, 2.9]
errorbar_rivers_df_all_bis2['Position']=[1, 2.1, 2.5, 2.9]
errorbar_farmland_df_all_bis2['Position']=[1, 2.1, 2.5, 2.9]

p = (ggplot()
     + geom_point(aes(x='(Position)', y='value', color='habitat'), data=median_baseline_point_df_all)
    #  + geom_point(aes(x='(Position)', y='Value', size='Cost100'), color='black', alpha=0.1, shape='o', data=median_urban_point_df_all_ter)
    #  + scale_size_continuous(range=(10, 20))
     + scale_color_manual(values=["#D14014", "#2ca02c", "#0E6EB3"])
     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', 'BAU', 'NRL', 'MAX'])
     + theme_bw()
     + theme(axis_text_x=element_blank()))
p.show()

# p.save(filename=overall_analysis + "boxplot_all_habitats_order3_values_all_scenarios.svg", width=10, height=8, dpi=600)

#### WITH STD

errorbar_urban_df_all_bis2


p = (ggplot()
     + geom_point(aes(x='(Position)', y='value', color='habitat'), data=median_baseline_point_df_all)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#D14014A7", width=0.1, size=0.2, data=errorbar_urban_df_all_bis2)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#2ca02cb3", width=0.1, size=0.2, data=errorbar_farmland_df_all_bis2)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#0E6EB3B2", width=0.1, size=0.2, data=errorbar_rivers_df_all_bis2)

    #  + geom_point(aes(x='(Position)', y='Value', size='Cost100'), color='black', alpha=0.1, shape='o', data=median_urban_point_df_all_ter)
    #  + scale_size_continuous(range=(10, 20))
     + scale_color_manual(values=["#D14014", "#2ca02c", "#0E6EB3"])
     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', 'BAU', 'NRL', 'MAX'])
     + theme_bw()
     + theme(axis_text_x=element_blank()))
p.show()

p.save(filename=overall_analysis + "boxplot_all_habitats_order3_values_all_scenarios_std2.svg", width=10, height=8, dpi=600)


#### COST


median_cost_point_df_all=pd.DataFrame({"habitat":["1urban", "2farmlands", "3rivers", "1urban", "2farmlands", "3rivers"],
                                           "scenario":["3nrl", "3nrl", "3nrl", "4max", "4max", "4max"],
                                           "cost":[median_urban_point_df_all_ter['Cost'].iloc[0], median_farmland_point_df_all_ter['Cost'].iloc[0], median_rivers_point_df_all_ter['Cost'].iloc[0],
                                                    median_urban_point_df_all_ter['Cost'].iloc[1], median_farmland_point_df_all_ter['Cost'].iloc[1], median_rivers_point_df_all_ter['Cost'].iloc[1]
                                                    ],
                                            "value":[median_urban_point_df_all_ter['Value'].iloc[0], median_farmland_point_df_all_ter['Value'].iloc[0], median_rivers_point_df_all_ter['Value'].iloc[0],
                                                    median_urban_point_df_all_ter['Value'].iloc[1], median_farmland_point_df_all_ter['Value'].iloc[1], median_rivers_point_df_all_ter['Value'].iloc[1]
                                                    ]})


median_cost_point_df_all['Position'] = median_cost_point_df_all['scenario'].map({
    '3nrl': 2.5,
    '4max': 2.9
})

p = (ggplot()
     + geom_point(aes(x='(Position)', y='value', color='habitat'), data=median_baseline_point_df_all)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#D14014A7", width=0.1, size=0.2, data=errorbar_urban_df_all_bis2)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#2ca02cb3", width=0.1, size=0.2, data=errorbar_farmland_df_all_bis2)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#0E6EB3B2", width=0.1, size=0.2, data=errorbar_rivers_df_all_bis2)

     + geom_point(aes(x='(Position)', y='value', size='cost'), color='black', alpha=0.1, shape='o', data=median_cost_point_df_all)
     + scale_size_continuous(range=(10, 20))
     + scale_color_manual(values=["#D14014", "#2ca02c", "#0E6EB3"])
     + labs(x='Time', y='Ecosystem service change (%)')
    #  + scale_x_discrete(labels=['2020', 'BAU', 'NRL', 'MAX'])
     + theme_bw()
     + theme(axis_text_x=element_blank()))
p.show()

p.save(filename=overall_analysis + "boxplot_all_habitats_order3_values_all_scenarios_std2_costs.svg", width=10, height=8, dpi=600)



#### JITTER

median_baseline_point_df_all2=median_baseline_point_df_all.copy()

median_baseline_point_df_all2['Position'] = [0.98,1,1.02, 2.08,2.1,2.12, 2.48,2.5,2.52, 2.88,2.9,2.92]
#     '1baseline': 1,
#     '2bau': 2.1,
#     '3nrl': 2.5,
#     '4max': 2.9
# })

errorbar_urban_df_all_bis3=errorbar_urban_df_all_bis2.copy()
errorbar_farmland_df_all_bis3=errorbar_farmland_df_all_bis2.copy()
errorbar_rivers_df_all_bis3=errorbar_rivers_df_all_bis2.copy()

errorbar_urban_df_all_bis3['Position'] = [0.98, 2.08, 2.48, 2.88]
errorbar_farmland_df_all_bis3['Position'] = [1, 2.1, 2.5, 2.9]
errorbar_rivers_df_all_bis3['Position'] = [1.02, 2.12, 2.52, 2.92]

median_cost_point_df_all2=median_cost_point_df_all.copy()
median_cost_point_df_all2['Position']=[2.48,2.5,2.52, 2.88,2.9,2.92]

p = (ggplot()
     + geom_point(aes(x='(Position)', y='value', color='habitat'), data=median_baseline_point_df_all2)

     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#D14014A7", width=0.1, size=0.2, data=errorbar_urban_df_all_bis3)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#2ca02cb3", width=0.1, size=0.2, data=errorbar_farmland_df_all_bis3)
     + geom_errorbar(aes(ymin='min', ymax='max', x='(Position)'), color="#0E6EB3B2", width=0.1, size=0.2, data=errorbar_rivers_df_all_bis3)

     + geom_point(aes(x='(Position)', y='value', size='cost'), color='black', alpha=0.1, shape='o', data=median_cost_point_df_all2)
     + scale_size_continuous(range=(10, 20))
     + scale_color_manual(values=["#D14014", "#2ca02c", "#0E6EB3"])
     + labs(x='Time', y='Ecosystem service change (%)')
     + geom_abline(intercept=0, slope=0, color="#464646FF")
    #  + scale_x_discrete(labels=['2020', 'BAU', 'NRL', 'MAX'])
     + theme_classic()
     + theme(axis_text_x=element_blank()))
p.show()

# p.save(filename=overall_analysis + "boxplot_all_habitats_order3_values_all_scenarios_std2_jitter.svg", width=10, height=8, dpi=600)
p.save(filename=overall_analysis + "boxplot_all_habitats_order3_values_all_scenarios_std2_costs_jitter.svg", width=10, height=8, dpi=600)


