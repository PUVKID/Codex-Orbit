"""Fit the complete desktop information before reducing any requested type size."""
from visuals import desktop_widget_layout

def fit_desktop_layout(width,height,title,available_width,available_height,**options):
    if any(type(value) is not int or value<=0 for value in (available_width,available_height)):
        raise ValueError('Invalid desktop work area')
    width=max(180,min(int(width),max(180,available_width)))
    candidate=desktop_widget_layout(width,available_height,title,**options)
    while candidate['minimum_height']>available_height and width<available_width:
        width=min(available_width,width+32)
        candidate=desktop_widget_layout(width,available_height,title,**options)
    height=max(candidate['minimum_height'],min(max(250,int(height)),available_height))
    layout=desktop_widget_layout(width,height,title,**options)
    return {'width':width,'height':min(height,available_height),'content_height':height,'layout':layout,
        'scroll_required':height>available_height,
        'fits':width<=available_width and height<=available_height}
