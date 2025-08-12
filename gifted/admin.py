from django.contrib import admin


from .models import (
    Artist, Album, MediaType, Genre, Track, Employee, Customer,
    Invoice, InvoiceLine, Playlist, PlaylistTrack
)

@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'artist')
    list_filter = ('artist',)
    search_fields = ('title', 'artist__name')
    ordering = ('title',)

@admin.register(MediaType)
class MediaTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'album', 'media_type', 'genre', 'unit_price')
    list_filter = ('album', 'media_type', 'genre')
    search_fields = ('name', 'album__title', 'composer')
    ordering = ('name',)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'title', 'email')
    list_filter = ('title', 'city', 'country')
    search_fields = ('first_name', 'last_name', 'email')
    ordering = ('last_name', 'first_name')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('id', 'first_name', 'last_name', 'email', 'support_rep')
    list_filter = ('country', 'support_rep')
    search_fields = ('first_name', 'last_name', 'email', 'company')
    ordering = ('last_name', 'first_name')

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'invoice_date', 'total')
    list_filter = ('invoice_date', 'billing_country')
    search_fields = ('customer__first_name', 'customer__last_name')
    ordering = ('-invoice_date',)

@admin.register(InvoiceLine)
class InvoiceLineAdmin(admin.ModelAdmin):
    list_display = ('id', 'invoice', 'track', 'unit_price', 'quantity')
    list_filter = ('invoice',)
    search_fields = ('track__name', 'invoice__id')
    ordering = ('invoice',)

@admin.register(Playlist)
class PlaylistAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(PlaylistTrack)
class PlaylistTrackAdmin(admin.ModelAdmin):
    list_display = ('playlist', 'track')
    list_filter = ('playlist',)
    search_fields = ('track__name', 'playlist__name')
    ordering = ('playlist', 'track')