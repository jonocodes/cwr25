from django.test import TestCase, Client
from django.urls import reverse
from .models import Picture, Keyphrase, AuthQuestion


class PictureModelTests(TestCase):
    """Test Picture model methods"""
    
    def setUp(self):
        self.photo = Picture.objects.create(
            filename='2007/test.jpg',
            campyear='2007',
            campsession='A',
            credit='Test Photographer'
        )
        self.video = Picture.objects.create(
            filename='2008/video.jpg',
            campyear='2008',
            youtubeid='dQw4w9WgXcQ'
        )
    
    def test_is_video(self):
        """Test is_video property"""
        self.assertFalse(self.photo.is_video)
        self.assertTrue(self.video.is_video)
    
    def test_get_photo_url(self):
        """Test photo URL generation"""
        url = self.photo.get_photo_url()
        self.assertIn('http://localhost:8080/photos/2007/test.jpg', url)
        
        # Video should return None
        self.assertIsNone(self.video.get_photo_url())
    
    def test_get_thumbnail_url(self):
        """Test thumbnail URL generation"""
        # Photo thumbnail
        url = self.photo.get_thumbnail_url()
        self.assertIn('http://localhost:8080/thumbnails/2007/test.jpg', url)
        
        # Video thumbnail (YouTube)
        url = self.video.get_thumbnail_url()
        self.assertIn('youtube.com', url)
        self.assertIn('dQw4w9WgXcQ', url)
    
    def test_picture_str(self):
        """Test string representation"""
        self.assertEqual(str(self.photo), '2007/test.jpg')


class KeyphraseModelTests(TestCase):
    """Test Keyphrase model"""
    
    def setUp(self):
        self.picture = Picture.objects.create(
            filename='2007/test.jpg',
            campyear='2007'
        )
    
    def test_create_keyphrase(self):
        """Test creating a keyphrase"""
        keyphrase = Keyphrase.objects.create(
            picture=self.picture,
            phrase='juggling'
        )
        self.assertEqual(keyphrase.phrase, 'juggling')
        self.assertEqual(keyphrase.picture, self.picture)
    
    def test_unique_together(self):
        """Test that picture+phrase combination is unique"""
        Keyphrase.objects.create(picture=self.picture, phrase='juggling')
        
        # Try to create duplicate - should raise error
        with self.assertRaises(Exception):
            Keyphrase.objects.create(picture=self.picture, phrase='juggling')
    
    def test_keyphrase_str(self):
        """Test string representation"""
        keyphrase = Keyphrase.objects.create(
            picture=self.picture,
            phrase='fire show'
        )
        self.assertIn('2007/test.jpg', str(keyphrase))
        self.assertIn('fire show', str(keyphrase))


class AuthQuestionModelTests(TestCase):
    """Test AuthQuestion model"""
    
    def setUp(self):
        self.question = AuthQuestion.objects.create(
            question="What color are %%?",
            answer1="teeth",
            answer2="teath"
        )
    
    def test_check_answer_correct(self):
        """Test checking correct answers"""
        self.assertTrue(self.question.check_answer('teeth'))
        self.assertTrue(self.question.check_answer('TEETH'))
        self.assertTrue(self.question.check_answer('  teeth  '))
        self.assertTrue(self.question.check_answer('teath'))
    
    def test_check_answer_incorrect(self):
        """Test checking incorrect answers"""
        self.assertFalse(self.question.check_answer('wrong'))
        self.assertFalse(self.question.check_answer(''))
    
    def test_check_answer_master_passwords(self):
        """Test master passwords work"""
        self.assertTrue(self.question.check_answer('w1nara1nb0w'))
        self.assertTrue(self.question.check_answer('teeth'))
        self.assertTrue(self.question.check_answer('teath'))


class LoginViewTests(TestCase):
    """Test login view"""
    
    def setUp(self):
        self.client = Client()
        self.question = AuthQuestion.objects.create(
            question="Test question %%?",
            answer1="test",
            answer2="answer"
        )
    
    def test_login_page_loads(self):
        """Test login page displays"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Camp Winnarainbow')
    
    def test_login_with_correct_answer(self):
        """Test successful login"""
        response = self.client.get(
            reverse('login'),
            {'id': self.question.id, 'answer': 'test'}
        )
        self.assertRedirects(response, reverse('home'))
        
        # Check session is set
        session = self.client.session
        self.assertTrue(session.get('authenticated'))
    
    def test_login_with_incorrect_answer(self):
        """Test failed login"""
        response = self.client.get(
            reverse('login'),
            {'id': self.question.id, 'answer': 'wrong'}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Incorrect answer')
    
    def test_login_with_master_password(self):
        """Test master password login"""
        response = self.client.get(
            reverse('login'),
            {'id': self.question.id, 'answer': 'w1nara1nb0w'}
        )
        self.assertRedirects(response, reverse('home'))


class SearchViewTests(TestCase):
    """Test search view"""
    
    def setUp(self):
        self.client = Client()
        # Set up authenticated session
        session = self.client.session
        session['authenticated'] = True
        session.save()
        
        # Create test pictures
        self.photo1 = Picture.objects.create(
            filename='2007/photo1.jpg',
            campyear='2007',
            campsession='A'
        )
        self.photo2 = Picture.objects.create(
            filename='2008/photo2.jpg',
            campyear='2008',
            campsession='B'
        )
        self.video = Picture.objects.create(
            filename='2007/video.jpg',
            campyear='2007',
            youtubeid='test123'
        )
    
    def test_search_requires_login(self):
        """Test search redirects if not logged in"""
        # Clear session
        self.client.session.flush()
        response = self.client.get(reverse('search'))
        self.assertRedirects(response, reverse('login'))
    
    def test_search_all_photos(self):
        """Test searching all photos"""
        response = self.client.get(reverse('search'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'photo1.jpg')
        self.assertContains(response, 'photo2.jpg')
    
    def test_search_by_year(self):
        """Test filtering by year"""
        response = self.client.get(reverse('search'), {'campyear': '2007'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '2007/photo1.jpg')
        self.assertNotContains(response, '2008/photo2.jpg')
    
    def test_search_by_session(self):
        """Test filtering by session"""
        response = self.client.get(reverse('search'), {'campsession': 'A'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'photo1.jpg')
        self.assertNotContains(response, 'photo2.jpg')
    
    def test_search_photos_only(self):
        """Test filtering to photos only"""
        response = self.client.get(reverse('search'), {'media': 'photos'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'photo1.jpg')
        self.assertNotContains(response, 'VIDEO')
    
    def test_search_videos_only(self):
        """Test filtering to videos only"""
        response = self.client.get(reverse('search'), {'media': 'videos'})
        self.assertEqual(response.status_code, 200)
        # Should only show 1 video
        self.assertEqual(len(response.context['page_obj']), 1)
        # Video should have the VIDEO badge
        self.assertContains(response, 'VIDEO')
    
    def test_infinite_scroll_htmx(self):
        """Test HTMX infinite scroll request"""
        response = self.client.get(
            reverse('search'),
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        # Should return partial template, not full page
        self.assertNotContains(response, '<html>')


class PictureDetailViewTests(TestCase):
    """Test picture detail view"""
    
    def setUp(self):
        self.client = Client()
        # Set up authenticated session
        session = self.client.session
        session['authenticated'] = True
        session.save()
        
        self.picture = Picture.objects.create(
            filename='2007/test.jpg',
            campyear='2007',
            credit='Test Photographer'
        )
        self.keyphrase = Keyphrase.objects.create(
            picture=self.picture,
            phrase='juggling'
        )
    
    def test_picture_detail_loads(self):
        """Test picture detail page displays"""
        response = self.client.get(
            reverse('picture_detail', args=[self.picture.id])
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '2007')
        self.assertContains(response, 'Test Photographer')
        self.assertContains(response, 'juggling')
    
    def test_picture_detail_404(self):
        """Test 404 for non-existent picture"""
        response = self.client.get(
            reverse('picture_detail', args=[99999])
        )
        self.assertEqual(response.status_code, 404)


class KeyphraseManagementTests(TestCase):
    """Test HTMX keyphrase add/remove"""
    
    def setUp(self):
        self.client = Client()
        # Set up authenticated session
        session = self.client.session
        session['authenticated'] = True
        session.save()
        
        self.picture = Picture.objects.create(
            filename='2007/test.jpg',
            campyear='2007'
        )
    
    def test_add_keyphrase(self):
        """Test adding a keyphrase via HTMX"""
        response = self.client.post(
            reverse('add_keyphrase', args=[self.picture.id]),
            {'phrase': 'fire show'},
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        
        # Check keyphrase was created
        self.assertTrue(
            Keyphrase.objects.filter(
                picture=self.picture,
                phrase='fire show'
            ).exists()
        )
    
    def test_add_duplicate_keyphrase(self):
        """Test adding duplicate keyphrase (should not create)"""
        Keyphrase.objects.create(picture=self.picture, phrase='juggling')
        
        initial_count = Keyphrase.objects.filter(picture=self.picture).count()
        
        response = self.client.post(
            reverse('add_keyphrase', args=[self.picture.id]),
            {'phrase': 'juggling'},
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        
        # Count should not increase
        final_count = Keyphrase.objects.filter(picture=self.picture).count()
        self.assertEqual(initial_count, final_count)
    
    def test_remove_keyphrase(self):
        """Test removing a keyphrase via HTMX"""
        keyphrase = Keyphrase.objects.create(
            picture=self.picture,
            phrase='to remove'
        )
        
        response = self.client.post(
            reverse('remove_keyphrase', args=[self.picture.id, keyphrase.id]),
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        
        # Check keyphrase was deleted
        self.assertFalse(
            Keyphrase.objects.filter(id=keyphrase.id).exists()
        )
    
    def test_add_empty_keyphrase(self):
        """Test that empty keyphrases are not added"""
        response = self.client.post(
            reverse('add_keyphrase', args=[self.picture.id]),
            {'phrase': '   '},
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        
        # No keyphrase should be created
        self.assertEqual(Keyphrase.objects.filter(picture=self.picture).count(), 0)


class HomeViewTests(TestCase):
    """Test home/search form view"""
    
    def setUp(self):
        self.client = Client()
        # Set up authenticated session
        session = self.client.session
        session['authenticated'] = True
        session.save()
        
        # Create test data
        Picture.objects.create(
            filename='2007/test1.jpg',
            campyear='2007',
            campsession='A',
            credit='Photographer One'
        )
        Picture.objects.create(
            filename='2008/test2.jpg',
            campyear='2008',
            youtubeid='test123'
        )
    
    def test_home_page_loads(self):
        """Test home page displays"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Search the Archives')
    
    def test_home_shows_statistics(self):
        """Test home page shows photo/video counts"""
        response = self.client.get(reverse('home'))
        self.assertContains(response, '1')  # 1 photo
        self.assertContains(response, '1')  # 1 video
    
    def test_home_shows_filter_options(self):
        """Test home page shows search filters"""
        response = self.client.get(reverse('home'))
        self.assertContains(response, '2007')
        self.assertContains(response, '2008')
        self.assertContains(response, '>A<')  # Session A in dropdown
        self.assertContains(response, 'Photographer One')


class InfiniteScrollTests(TestCase):
    """Test infinite scroll functionality"""
    
    def setUp(self):
        # Create a test user session
        session = self.client.session
        session['authenticated'] = True
        session.save()
        
        # Create test photos for pagination (100 photos = ~4 pages at 24/page)
        for i in range(100):
            Picture.objects.create(
                filename=f'2020/test{i:03d}.jpg',
                campyear='2020',
                campsession='A',
                credit='Test Photographer'
            )
    
    def test_first_page_returns_full_template(self):
        """First page should return full search template"""
        response = self.client.get(reverse('search'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'photos/search.html')
        self.assertContains(response, 'Search Results')
        
    def test_first_page_pagination(self):
        """First page should show 24 photos"""
        response = self.client.get(reverse('search'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['page_obj']), 24)
        self.assertTrue(response.context['page_obj'].has_next())
        
    def test_second_page_htmx_returns_partial(self):
        """HTMX request for second page should return only photo grid"""
        response = self.client.get(
            reverse('search') + '?page=2',
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'photos/partials/photo_grid.html')
        # Should not contain full page elements
        self.assertNotContains(response, 'Search Results')
        
    def test_second_page_pagination(self):
        """Second page should show 24 photos"""
        response = self.client.get(
            reverse('search') + '?page=2',
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['page_obj']), 24)
        self.assertTrue(response.context['page_obj'].has_next())
        
    def test_infinite_scroll_with_filters(self):
        """Infinite scroll should preserve search filters"""
        # Add a second year
        for i in range(25):
            Picture.objects.create(
                filename=f'2021/test{i:03d}.jpg',
                campyear='2021',
                campsession='B',
                credit='Another Photographer'
            )
        
        # Filter by year 2020
        response = self.client.get(reverse('search') + '?campyear=2020')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['page_obj']), 24)
        
        # Get second page with same filter
        response = self.client.get(
            reverse('search') + '?campyear=2020&page=2',
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['page_obj']), 24)
        # Verify all photos are from 2020
        for photo in response.context['page_obj']:
            self.assertEqual(photo.campyear, '2020')
    
    def test_last_page_has_no_next(self):
        """Last page should indicate no more pages"""
        # With 100 photos and 24 per page, last page is page 5 (pages 1-4 have 24, page 5 has 4)
        response = self.client.get(
            reverse('search') + '?page=5',
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        page_obj = response.context['page_obj']
        self.assertFalse(page_obj.has_next())
        self.assertEqual(page_obj.number, 5)
        self.assertEqual(len(page_obj), 4)  # 100 % 24 = 4 photos on last page
        
    def test_invalid_page_returns_last_page(self):
        """Invalid page number should return last valid page"""
        response = self.client.get(
            reverse('search') + '?page=999',
            HTTP_HX_REQUEST='true'
        )
        self.assertEqual(response.status_code, 200)
        page_obj = response.context['page_obj']
        self.assertEqual(page_obj.number, 5)  # Last page
    
    def test_multiple_pages_sequential(self):
        """Test that multiple pages can be loaded sequentially"""
        # Load pages 1-4 in sequence
        for page_num in range(1, 5):
            response = self.client.get(
                reverse('search') + f'?page={page_num}',
                HTTP_HX_REQUEST='true' if page_num > 1 else None
            )
            self.assertEqual(response.status_code, 200)
            page_obj = response.context['page_obj']
            self.assertEqual(page_obj.number, page_num)
            self.assertEqual(len(page_obj), 24)
            self.assertTrue(page_obj.has_next())
        
    def test_htmx_header_detection(self):
        """View should detect HTMX requests correctly"""
        # Regular request
        response = self.client.get(reverse('search'))
        self.assertTemplateUsed(response, 'photos/search.html')
        
        # HTMX request
        response = self.client.get(
            reverse('search') + '?page=2',
            HTTP_HX_REQUEST='true'
        )
        self.assertTemplateUsed(response, 'photos/partials/photo_grid.html')
