from django.db import models


class Artist(models.Model):
    id = models.AutoField(db_column='ArtistId', primary_key=True)
    name = models.CharField(db_column='Name', max_length=120, blank=True, null=True)

    class Meta:
        db_table = 'Artist'
        verbose_name = 'Artist'
        verbose_name_plural = 'Artists'

    def __str__(self):
        return self.name or f'Artist {self.id}'


class Album(models.Model):
    id = models.AutoField(db_column='AlbumId', primary_key=True)
    title = models.CharField(db_column='Title', max_length=160)
    artist = models.ForeignKey(
        Artist, 
        models.CASCADE, 
        db_column='ArtistId',
        related_name='albums'
    )

    class Meta:
        db_table = 'Album'
        verbose_name = 'Album'
        verbose_name_plural = 'Albums'

    def __str__(self):
        return self.title


class MediaType(models.Model):
    id = models.AutoField(db_column='MediaTypeId', primary_key=True)
    name = models.CharField(db_column='Name', max_length=120, blank=True, null=True)

    class Meta:
        db_table = 'MediaType'
        verbose_name = 'Media Type'
        verbose_name_plural = 'Media Types'

    def __str__(self):
        return self.name or f'Media Type {self.id}'


class Genre(models.Model):
    id = models.AutoField(db_column='GenreId', primary_key=True)
    name = models.CharField(db_column='Name', max_length=120, blank=True, null=True)

    class Meta:
        db_table = 'Genre'
        verbose_name = 'Genre'
        verbose_name_plural = 'Genres'

    def __str__(self):
        return self.name or f'Genre {self.id}'


class Track(models.Model):
    id = models.AutoField(db_column='TrackId', primary_key=True)
    name = models.CharField(db_column='Name', max_length=200)
    album = models.ForeignKey(
        Album, 
        models.SET_NULL, 
        db_column='AlbumId', 
        blank=True, 
        null=True,
        related_name='tracks'
    )
    media_type = models.ForeignKey(
        MediaType, 
        models.CASCADE, 
        db_column='MediaTypeId',
        related_name='tracks'
    )
    genre = models.ForeignKey(
        Genre, 
        models.SET_NULL, 
        db_column='GenreId', 
        blank=True, 
        null=True,
        related_name='tracks'
    )
    composer = models.CharField(db_column='Composer', max_length=220, blank=True, null=True)
    milliseconds = models.PositiveIntegerField(db_column='Milliseconds')
    bytes = models.PositiveIntegerField(db_column='Bytes', blank=True, null=True)
    unit_price = models.DecimalField(db_column='UnitPrice', max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'Track'
        verbose_name = 'Track'
        verbose_name_plural = 'Tracks'

    def __str__(self):
        return self.name


class Employee(models.Model):
    id = models.AutoField(db_column='EmployeeId', primary_key=True)
    last_name = models.CharField(db_column='LastName', max_length=20)
    first_name = models.CharField(db_column='FirstName', max_length=20)
    title = models.CharField(db_column='Title', max_length=30, blank=True, null=True)
    reports_to = models.ForeignKey(
        'self', 
        models.SET_NULL, 
        db_column='ReportsTo', 
        blank=True, 
        null=True,
        related_name='subordinates'
    )
    birth_date = models.DateTimeField(db_column='BirthDate', blank=True, null=True)
    hire_date = models.DateTimeField(db_column='HireDate', blank=True, null=True)
    address = models.CharField(db_column='Address', max_length=70, blank=True, null=True)
    city = models.CharField(db_column='City', max_length=40, blank=True, null=True)
    state = models.CharField(db_column='State', max_length=40, blank=True, null=True)
    country = models.CharField(db_column='Country', max_length=40, blank=True, null=True)
    postal_code = models.CharField(db_column='PostalCode', max_length=10, blank=True, null=True)
    phone = models.CharField(db_column='Phone', max_length=24, blank=True, null=True)
    fax = models.CharField(db_column='Fax', max_length=24, blank=True, null=True)
    email = models.EmailField(db_column='Email', max_length=60, blank=True, null=True)

    class Meta:
        db_table = 'Employee'
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Customer(models.Model):
    id = models.AutoField(db_column='CustomerId', primary_key=True)
    first_name = models.CharField(db_column='FirstName', max_length=40)
    last_name = models.CharField(db_column='LastName', max_length=20)
    company = models.CharField(db_column='Company', max_length=80, blank=True, null=True)
    address = models.CharField(db_column='Address', max_length=70, blank=True, null=True)
    city = models.CharField(db_column='City', max_length=40, blank=True, null=True)
    state = models.CharField(db_column='State', max_length=40, blank=True, null=True)
    country = models.CharField(db_column='Country', max_length=40, blank=True, null=True)
    postal_code = models.CharField(db_column='PostalCode', max_length=10, blank=True, null=True)
    phone = models.CharField(db_column='Phone', max_length=24, blank=True, null=True)
    fax = models.CharField(db_column='Fax', max_length=24, blank=True, null=True)
    email = models.EmailField(db_column='Email', max_length=60)
    support_rep = models.ForeignKey(
        Employee, 
        models.SET_NULL, 
        db_column='SupportRepId', 
        blank=True, 
        null=True,
        related_name='customers'
    )

    class Meta:
        db_table = 'Customer'
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Invoice(models.Model):
    id = models.AutoField(db_column='InvoiceId', primary_key=True)
    customer = models.ForeignKey(
        Customer, 
        models.CASCADE, 
        db_column='CustomerId',
        related_name='invoices'
    )
    invoice_date = models.DateTimeField(db_column='InvoiceDate')
    billing_address = models.CharField(db_column='BillingAddress', max_length=70, blank=True, null=True)
    billing_city = models.CharField(db_column='BillingCity', max_length=40, blank=True, null=True)
    billing_state = models.CharField(db_column='BillingState', max_length=40, blank=True, null=True)
    billing_country = models.CharField(db_column='BillingCountry', max_length=40, blank=True, null=True)
    billing_postal_code = models.CharField(db_column='BillingPostalCode', max_length=10, blank=True, null=True)
    total = models.DecimalField(db_column='Total', max_digits=10, decimal_places=2)

    class Meta:
        db_table = 'Invoice'
        verbose_name = 'Invoice'
        verbose_name_plural = 'Invoices'

    def __str__(self):
        return f'Invoice {self.id}'


class InvoiceLine(models.Model):
    id = models.AutoField(db_column='InvoiceLineId', primary_key=True)
    invoice = models.ForeignKey(
        Invoice, 
        models.CASCADE, 
        db_column='InvoiceId',
        related_name='invoice_lines'
    )
    track = models.ForeignKey(
        Track, 
        models.CASCADE, 
        db_column='TrackId',
        related_name='invoice_lines'
    )
    unit_price = models.DecimalField(db_column='UnitPrice', max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(db_column='Quantity')

    class Meta:
        db_table = 'InvoiceLine'
        verbose_name = 'Invoice Line'
        verbose_name_plural = 'Invoice Lines'

    def __str__(self):
        return f'Invoice Line {self.id}'


class Playlist(models.Model):
    id = models.AutoField(db_column='PlaylistId', primary_key=True)
    name = models.CharField(db_column='Name', max_length=120, blank=True, null=True)

    class Meta:
        db_table = 'Playlist'
        verbose_name = 'Playlist'
        verbose_name_plural = 'Playlists'

    def __str__(self):
        return self.name or f'Playlist {self.id}'


class PlaylistTrack(models.Model):
    playlist = models.ForeignKey(
        Playlist, 
        models.CASCADE, 
        db_column='PlaylistId',
        related_name='playlist_tracks'
    )
    track = models.ForeignKey(
        Track, 
        models.CASCADE, 
        db_column='TrackId',
        related_name='playlist_tracks'
    )

    class Meta:
        db_table = 'PlaylistTrack'
        verbose_name = 'Playlist Track'
        verbose_name_plural = 'Playlist Tracks'
        unique_together = (('playlist', 'track'),)

    def __str__(self):
        return f'{self.playlist} - {self.track}'