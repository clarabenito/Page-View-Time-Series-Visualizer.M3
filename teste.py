import time_series_visualizer as tsv

# testa se as funções existem e rodam sem dar erro
try:
    fig1 = tsv.draw_line_plot()
    print("✓ Line plot funcionou")
    
    fig2 = tsv.draw_bar_plot() 
    print("✓ Bar plot funcionou")
    
    fig3 = tsv.draw_box_plot()
    print("✓ Box plot funcionou")
    
    print("Tudo certo! Arquivos salvos: line_plot.png, bar_plot.png, box_plot.png")
    
except Exception as e:
    print(f"Deu ruim: {e}")
