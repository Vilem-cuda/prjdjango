from django.shortcuts import render, redirect, get_object_or_404
from .models import Trade
from .forms import TradeForm
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    trades = Trade.objects.filter(user=request.user).order_by('-date')[:5]
    total_profit = sum(t.profit_loss() for t in trades)
    return render(request, 'journal/dashboard.html', {'trades': trades, 'total_profit': total_profit})

@login_required
def trade_list(request):
    trades = Trade.objects.filter(user=request.user)
    return render(request, 'journal/trade_list.html', {'trades': trades})

@login_required
def trade_detail(request, pk):
    trade = get_object_or_404(Trade, pk=pk, user=request.user)
    return render(request, 'journal/trade_detail.html', {'trade': trade})

@login_required
def add_trade(request):
    if request.method == "POST":
        form = TradeForm(request.POST)
        if form.is_valid():
            trade = form.save(commit=False)
            trade.user = request.user
            trade.save()
            return redirect('trade_list')
    else:
        form = TradeForm()
    return render(request, 'journal/trade_form.html', {'form': form})

@login_required
def edit_trade(request, pk):
    trade = get_object_or_404(Trade, pk=pk, user=request.user)
    if request.method == "POST":
        form = TradeForm(request.POST, instance=trade)
        if form.is_valid():
            form.save()
            return redirect('trade_detail', pk=trade.pk)
    else:
        form = TradeForm(instance=trade)
    return render(request, 'journal/trade_form.html', {'form': form})