from django import forms
from django.utils import timezone
from .models import Booking


class BookingForm(forms.ModelForm):

    class Meta:

        model = Booking

        fields = [
            'name',
            'phone',
            'service',
            'date',
            'time',
            'message',
        ]

        widgets = {
            'date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),

            'time': forms.TimeInput(
                attrs={
                    'type': 'time'
                }
            ),
        }

    def clean_date(self):

        selected_date = self.cleaned_data['date']

        today = timezone.localdate()

        if selected_date < today:

            raise forms.ValidationError(
                "You cannot book an appointment for a past date."
            )

        return selected_date

    def clean(self):

        cleaned_data = super().clean()

        service = cleaned_data.get('service')
        date = cleaned_data.get('date')
        time = cleaned_data.get('time')

        if service and date and time:

            existing_booking = Booking.objects.filter(
                service=service,
                date=date,
                time=time
            ).exists()

            if existing_booking:

                raise forms.ValidationError(
                    "This service is already booked for the selected date and time."
                )

        return cleaned_data


class RescheduleForm(forms.ModelForm):

    class Meta:

        model = Booking

        fields = [
            'date',
            'time',
        ]

        widgets = {

            'date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),

            'time': forms.TimeInput(
                attrs={
                    'type': 'time'
                }
            ),
        }

    def clean_date(self):

        selected_date = self.cleaned_data['date']

        today = timezone.localdate()

        if selected_date < today:

            raise forms.ValidationError(
                "You cannot reschedule to a past date."
            )

        return selected_date