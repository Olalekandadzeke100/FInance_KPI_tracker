import os
import pandas as pd
from django.shortcuts import render
from .forms import UploadForm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

CHART_DIR = os.path.join(os.path.dirname(__file__), 'static', 'charts')

def index(request):
    context = {'chart_paths': []}
    if request.method == 'POST':
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            df = pd.read_csv(request.FILES['file'])
            df['date'] = pd.to_datetime(df['date'], errors='coerce')
            df = df.dropna(subset=['date', 'amount'])
            df['month'] = df['date'].dt.to_period('M').astype(str)
            by_month = df.groupby('month')['amount'].sum()
            os.makedirs(CHART_DIR, exist_ok=True)
            chart_path = os.path.join(CHART_DIR, 'web_net_by_month.png')
            plt.figure()
            by_month.plot(kind='line', marker='o', title='Net by Month (Web)')
            plt.tight_layout(); plt.savefig(chart_path); plt.close()
            context['chart_paths'] = ['reports/static/charts/web_net_by_month.png']
    else:
        form = UploadForm()
    context['form'] = form
    return render(request, 'reports/index.html', context)
